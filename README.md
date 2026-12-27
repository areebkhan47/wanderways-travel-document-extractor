# WanderWays Travel Document Extractor

An AI-powered travel document extraction system designed for WanderWays Travel. The project aims to automate the extraction of structured information from supplier invoices and travel booking forms.

The system uses synthetic travel documents to develop and evaluate document extraction, data validation, and accuracy measurement capabilities.

## 1. Project Objectives

The main objectives are:

Generate realistic synthetic travel invoices and booking forms.
Support PDF and PNG document formats.
Create ground-truth JSON labels for extraction evaluation.
Include deliberately malformed documents to test error handling.
Establish a dataset for developing and evaluating an AI-powered document extraction system.

## 2. Task 1: Synthetic Dataset

Task 1 focuses on generating a labelled dataset containing 40 sample documents.

### Dataset Summary

| Document Category | PDF | PNG | Total |
|---|---:|---:|---:|
| Invoices | 14 | 3 | 17 |
| Booking Forms | 14 | 4 | 18 |
| Malformed Documents | 3 | 2 | 5 |
| **Total** | **31** | **9** | **40** |

The five malformed documents are stored separately from valid documents.

### Dataset Features

The generated documents include:

Multiple suppliers.
Different currencies and currency symbols.
Mixed date formats.
Different document layouts.
Synthetic passenger and booking information.
Phone-style PNG document images.
Deliberately malformed PDF and PNG files.

All generated documents contain fictional information and are not real financial or travel records.

## 3. Project Structure

```text
wanderways-travel-document-extractor/
│
├── generator/
│   ├── __init__.py
│   ├── data_generator.py
│   ├── document_generator.py
│   └── generate_dataset.py
│
├── dataset/
│   ├── pdf/
│   │   ├── invoices/
│   │   └── booking_forms/
│   │
│   ├── png/
│   │   ├── invoices/
│   │   └── booking_forms/
│   │
│   └── malformed/
│
├── labels/
│   └── ground_truth.json
│
├── tests/
│   └── test_data_generator.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

### Important Files

- `data_generator.py`: Generates synthetic travel records and ground-truth labels.
- `document_generator.py`: Generates PDF, PNG, and malformed documents.
- `generate_dataset.py`: Coordinates the complete dataset generation process.
- `ground_truth.json`: Stores the expected field values for all generated documents.
- `test_data_generator.py`: Contains automated tests for dataset validation.

## 4. Installation and Setup

### Requirements

- Python 3.11 or later.
- pip.
- Git.

### Clone the Repository

```bash
git clone https://github.com/areebkhan47/wanderways-travel-document-extractor.git
```

Navigate into the project directory:

```bash
cd wanderways-travel-document-extractor
```

### Create a Virtual Environment

Windows:

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

### Install Dependencies

```powershell
pip install -r requirements.txt
```

## 5. Generate the Complete Dataset

The complete dataset can be generated using a single command:

```powershell
python -m generator.generate_dataset
```

This command automatically:

1. Cleans previously generated document folders.
2. Generates 35 synthetic travel records.
3. Creates 28 PDF documents.
4. Creates 7 phone-style PNG documents.
5. Generates 5 deliberately malformed documents.
6. Creates ground-truth labels for all 40 documents.
7. Saves the labels in `labels/ground_truth.json`.

**Important:** Running the generator removes and recreates the generated folders inside `dataset/pdf`, `dataset/png`, and `dataset/malformed`. It also overwrites the ground-truth JSON file.

The generated records use fixed random seeds to support reproducibility.

## 6. Ground-Truth Labels

The file `labels/ground_truth.json` contains the expected information associated with every generated document.

Each label includes document identification metadata, file information, and extraction fields.

### Extraction Fields

The dataset defines nine extraction fields:

| Field | Description |
|---|---|
| `invoice_number` | Unique invoice identification number. |
| `supplier_name` | Name of the travel supplier. |
| `booking_reference` | Travel booking reference number. |
| `issue_date` | Date the invoice or booking document was issued. |
| `travel_start_date` | Starting date of the journey. |
| `travel_end_date` | Ending date of the journey. |
| `passenger_count` | Number of passengers. |
| `total_amount` | Total booking or invoice amount. |
| `currency` | Currency code associated with the amount. |

### Additional Metadata

| Field | Description |
|---|---|
| `document_id` | Unique identifier assigned to each sample. |
| `document_type` | Document category: invoice, booking_form, or unknown. |
| `file_path` | Relative path to the corresponding document. |
| `file_status` | Indicates whether the document is valid or unreadable. |

### Example Label

```json
{
    "document_id": "WW-001",
    "document_type": "invoice",
    "invoice_number": "INV-12345",
    "supplier_name": "Skyline Travels",
    "booking_reference": "WWB-123456",
    "issue_date": "2026-01-15",
    "travel_start_date": "2026-02-20",
    "travel_end_date": "2026-02-25",
    "passenger_count": 2,
    "total_amount": 1250.50,
    "currency": "USD",
    "file_path": "dataset/pdf/invoices/invoice_01.pdf",
    "file_status": "valid"
}
```

The example illustrates the label structure; actual values are generated automatically.

### Missing and Unreadable Values

Booking forms have a `null` invoice number because they do not contain an invoice number.
Malformed documents have `null` values for all nine extraction fields.
Malformed documents use `document_type: "unknown"` and `file_status: "unreadable"`.

This distinction allows unreadable documents to be handled separately during future extraction evaluation.

## 7. Automated Testing

The project uses pytest to validate the generated records and ground-truth dataset.

Run all tests:

```powershell
python -m pytest -v
```

The current test suite contains 12 tests covering:

Total generated records.
Invoice and booking form distribution.
Unique document IDs.
Required extraction fields.
Booking forms without invoice numbers.
Valid travel dates.
Ground-truth consistency.
Total ground-truth labels.
Existing document file paths.
Number of malformed documents.
Null extraction values for malformed documents.
Unique ground-truth document IDs.

**Current test status: 12 tests passed.**

## 8. Data Quality

This dataset is intended for development and testing purposes.

Important limitations:

All documents contain synthetic information.
Generated layouts do not represent every possible supplier document format.
PNG images simulate phone photographs but do not represent the full range of real-world image quality problems.
Malformed documents are deliberately unreadable samples rather than realistic examples of every document corruption scenario.
The dataset is relatively small and should not be considered sufficient for production-level model training.


## 9. Privacy and Security

Only synthetic sample data is used in this project.

No real customer information, supplier invoices, payment details, or personal travel records should be added to the public repository.

Future development should include appropriate input validation, secure file handling, and protection of sensitive information.

## 10. Future Development

Planned project stages include:

AI-based PDF and image document extraction.
Structured JSON output.
Field-level validation using a defined schema.
Extraction accuracy measurement against ground-truth labels.
Processing cost and performance evaluation.
Security and quality documentation.
Application deployment and handover documentation.

---

**Project:** WanderWays Travel Document Extractor  
**Current Milestone:** Task 1 – Synthetic Dataset Generation and Ground-Truth Labelling  
**Repository:** areebkhan47/wanderways-travel-document-extractor