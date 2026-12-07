package com.example.billing;

import org.springframework.web.bind.annotation.*;

public class InvoiceDto {
    public String id;
    public Double amount;
}

/** Spring REST controller for customer invoices. */
@RestController
@RequestMapping("/api/invoices")
public class InvoiceController {

    /** Retrieve an invoice by ID. */
    @GetMapping("/{invoiceId}")
    public InvoiceDto getInvoice(@PathVariable String invoiceId) {
        return new InvoiceDto();
    }

    /** Create a new invoice. */
    @PostMapping
    @PreAuthorize("hasRole('FINANCE')")
    public InvoiceDto createInvoice(@RequestBody InvoiceDto dto) {
        return dto;
    }
}
