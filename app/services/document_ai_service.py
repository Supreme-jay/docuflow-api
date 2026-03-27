def classify_document(title: str, file_name: str, file_type: str) -> dict:
    text = f"{title} {file_name} {file_type}".lower()

    document_type = "unknown"
    extracted_data = "No structured fields extracted."
    summary = "Document uploaded and awaiting review."

    if "invoice" in text:
        document_type = "invoice"
        extracted_data = "Possible fields: invoice_number, vendor_name, amount, due_date"
        summary = "Invoice document detected and prepared for review."
    elif "contract" in text or "agreement" in text:
        document_type = "contract"
        extracted_data = "Possible fields: parties, start_date, end_date, contract_value"
        summary = "Contract-like document detected and prepared for review."
    elif "receipt" in text:
        document_type = "receipt"
        extracted_data = "Possible fields: merchant, transaction_date, total_amount"
        summary = "Receipt document detected and prepared for review."
    elif "id" in text or "passport" in text or "license" in text:
        document_type = "id_document"
        extracted_data = "Possible fields: full_name, document_number, expiry_date"
        summary = "Identification document detected and prepared for review."
    elif "application" in text or "form" in text:
        document_type = "application_form"
        extracted_data = "Possible fields: applicant_name, submission_date, reference_number"
        summary = "Application form detected and prepared for review."

    return {
        "document_type": document_type,
        "extracted_data": extracted_data,
        "summary": summary,
    }