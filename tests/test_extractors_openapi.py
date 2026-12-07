"""Unit tests for all 5 API framework extractors and OpenAPI 3.1 generation."""

from __future__ import annotations

from pathlib import Path

from docagent.analyzers.registry import AnalyzerRegistry
from docagent.extractors.api.registry import APIExtractorRegistry
from docagent.generators.openapi import build_openapi_spec, generate_api_docs
from docagent.ir.models import FrameworkKind, HttpMethod, Language, ProjectIR
from docagent.scanner.scanner import ScannedFile, compute_sha256


def _analyze_with_api(tmp_path: Path, rel_path: str, code: str, lang: Language) -> tuple[ProjectIR, object]:
    full = tmp_path / rel_path
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(code, encoding="utf-8")
    sf = ScannedFile(
        absolute_path=full,
        relative_path=rel_path,
        language=lang,
        sha256=compute_sha256(code.encode("utf-8")),
        size_bytes=len(code.encode("utf-8")),
    )
    mod = AnalyzerRegistry().analyze(sf)
    APIExtractorRegistry().extract_for_module(mod, code)
    project = ProjectIR(
        project_name="TestAPI",
        root_path=str(tmp_path),
        modules=[mod],
        schemas={sc.name: sc for sc in mod.schemas},
        endpoints=list(mod.endpoints),
    )
    return project, mod


def test_fastapi_extractor_and_openapi_validation(tmp_path: Path) -> None:
    """FastAPIExtractor + build_openapi_spec produce a valid OpenAPI 3.1 spec."""
    code = '''from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/users", tags=["users"])

class UserIn(BaseModel):
    email: str
    age: int = 18

class UserOut(BaseModel):
    id: int
    email: str

def get_current_user():
    return {"id": 1}

@router.post("/", response_model=UserOut, status_code=201)
async def create_user(payload: UserIn, user=Depends(get_current_user)) -> UserOut:
    """Create a new user."""
    if not payload.email:
        raise HTTPException(status_code=400, detail="Invalid email")
    return UserOut(id=1, email=payload.email)

@router.get("/{user_id}", response_model=UserOut)
async def get_user(user_id: int, include_profile: bool = False) -> UserOut:
    """Retrieve a user by ID."""
    raise HTTPException(status_code=404, detail="Not found")
'''
    project, _ = _analyze_with_api(tmp_path, "app/api/users.py", code, Language.PYTHON)
    assert len(project.endpoints) == 2

    post_ep = next(e for e in project.endpoints if e.method == HttpMethod.POST)
    assert post_ep.framework == FrameworkKind.FASTAPI
    assert post_ep.path == "/users"
    assert post_ep.request_body_schema == "UserIn"
    assert post_ep.auth_required is True
    assert 400 in post_ep.error_codes

    get_ep = next(e for e in project.endpoints if e.method == HttpMethod.GET)
    assert get_ep.path == "/users/{user_id}"
    assert any(p.name == "user_id" and p.required for p in get_ep.parameters)
    assert any(p.name == "include_profile" and not p.required for p in get_ep.parameters)

    spec = build_openapi_spec(project)
    assert spec["openapi"] == "3.1.0"
    assert "/users" in spec["paths"]
    assert "/users/{user_id}" in spec["paths"]
    assert "UserIn" in spec["components"]["schemas"]

    out_files = generate_api_docs(project, tmp_path / "docs" / "api", lang="fr")
    assert (tmp_path / "docs" / "api" / "openapi.yaml").is_file()
    assert (tmp_path / "docs" / "api" / "README.md").is_file()
    assert len(out_files) == 2


def test_flask_extractor(tmp_path: Path) -> None:
    """FlaskExtractor parses Blueprint prefixes, methods, path params, and abort codes."""
    code = '''from flask import Blueprint, abort

bp = Blueprint("orders", __name__, url_prefix="/orders")

@bp.route("/<int:order_id>", methods=["GET", "DELETE"])
def handle_order(order_id: int):
    """Fetch or delete an order."""
    if order_id <= 0:
        abort(404)
    return {"id": order_id}
'''
    project, _ = _analyze_with_api(tmp_path, "app/routes/orders.py", code, Language.PYTHON)
    assert len(project.endpoints) == 2
    assert {e.method for e in project.endpoints} == {HttpMethod.GET, HttpMethod.DELETE}
    assert project.endpoints[0].path == "/orders/{order_id}"
    assert 404 in project.endpoints[0].error_codes


def test_express_extractor(tmp_path: Path) -> None:
    """ExpressExtractor detects Express routes, TS body schemas, query params, and errors."""
    code = """import express, { Request, Response } from 'express';

export interface CreateItemDto {
  name: string;
  price: number;
}

const router = express.Router();

// Create item endpoint
router.post('/items', authMiddleware, (req: Request, res: Response) => {
  const payload = req.body as CreateItemDto;
  if (!payload.name) return res.status(400).json({ error: 'bad' });
  return res.status(201).json(payload);
});

router.get('/items/:itemId', (req: Request, res: Response) => {
  const verbose = req.query.verbose;
  return res.status(404).json({ verbose });
});
"""
    project, _ = _analyze_with_api(tmp_path, "src/routes/items.ts", code, Language.TYPESCRIPT)
    assert len(project.endpoints) == 2
    post_ep = next(e for e in project.endpoints if e.method == HttpMethod.POST)
    assert post_ep.request_body_schema == "CreateItemDto"
    assert post_ep.auth_required is True
    assert 400 in post_ep.error_codes
    get_ep = next(e for e in project.endpoints if e.method == HttpMethod.GET)
    assert get_ep.path == "/items/{itemId}"
    assert any(p.name == "verbose" for p in get_ep.parameters)


def test_nestjs_extractor(tmp_path: Path) -> None:
    """NestJSExtractor detects @Controller and @Get/@Post decorators."""
    code = """@Controller('products')
export class ProductsController {
  @Get(':id')
  async findOne(@Param('id') id: string, @Query('full') full?: boolean): Promise<ProductDto> {
    return {} as ProductDto;
  }

  @Post()
  @UseGuards(JwtAuthGuard)
  async create(@Body() dto: CreateProductDto): Promise<ProductDto> {
    return {} as ProductDto;
  }
}
"""
    project, _ = _analyze_with_api(tmp_path, "src/products.controller.ts", code, Language.TYPESCRIPT)
    assert len(project.endpoints) == 2
    get_ep = next(e for e in project.endpoints if e.method == HttpMethod.GET)
    assert get_ep.path == "/products/{id}"
    post_ep = next(e for e in project.endpoints if e.method == HttpMethod.POST)
    assert post_ep.auth_required is True
    assert post_ep.request_body_schema == "CreateProductDto"


def test_spring_extractor(tmp_path: Path) -> None:
    """SpringExtractor detects @RestController, @RequestMapping, and @GetMapping/@PostMapping."""
    code = """package com.example.api;

import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/v1/accounts")
public class AccountController {

    @GetMapping("/{accountId}")
    public ResponseEntity<AccountDto> getAccount(@PathVariable String accountId) {
        return null;
    }

    @PostMapping
    @PreAuthorize("hasRole('ADMIN')")
    public AccountDto createAccount(@RequestBody CreateAccountDto dto) {
        return null;
    }
}
"""
    project, _ = _analyze_with_api(tmp_path, "src/AccountController.java", code, Language.JAVA)
    assert len(project.endpoints) == 2
    get_ep = next(e for e in project.endpoints if e.method == HttpMethod.GET)
    assert get_ep.path == "/api/v1/accounts/{accountId}"
    post_ep = next(e for e in project.endpoints if e.method == HttpMethod.POST)
    assert post_ep.path == "/api/v1/accounts"
    assert post_ep.auth_required is True
    assert post_ep.request_body_schema == "CreateAccountDto"
