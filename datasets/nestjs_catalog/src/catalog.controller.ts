export interface CreateProductDto {
  sku: string;
  name: string;
  price: number;
}

export interface ProductDto {
  id: string;
  sku: string;
  name: string;
  price: number;
}

/** NestJS controller for product catalog. */
@Controller("catalog")
export class CatalogController {
  /** List all catalog products. */
  @Get()
  async findAll(): Promise<ProductDto[]> {
    return [];
  }

  /** Fetch one product by ID. */
  @Get(":id")
  async findOne(@Param("id") id: string): Promise<ProductDto> {
    return { id, sku: "SKU-1", name: "Item", price: 10 };
  }

  /** Create a new catalog product. */
  @Post()
  @UseGuards(JwtAuthGuard)
  async create(@Body() dto: CreateProductDto): Promise<ProductDto> {
    return { id: "1", ...dto };
  }
}
