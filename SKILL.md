---
name: auto-form-filler
description: Automatic form filling tool that extracts information from resumes and previously filled forms to auto-complete new forms. Use when filling out job applications, registration forms, or any repetitive data entry tasks.
---

# Auto Form Filler

## Overview

This skill provides a comprehensive solution for automatic form filling by extracting information from resumes and previously filled forms. It streamlines the process of completing repetitive forms by intelligently matching and transferring relevant data fields.

## Core Capabilities

### Resume Analysis
- Extracting personal information (name, contact details, address)
- Identifying education history and qualifications
- Recognizing work experience and employment history
- Detecting skills, certifications, and achievements

### Form Analysis
- Identifying form fields and their types
- Mapping form fields to resume sections
- Handling different form formats (online, PDF, Word)
- Managing conditional form fields

### Data Transfer
- Automatically filling matching fields
- Handling field name variations and synonyms
- Preserving formatting and data integrity
- Providing options for manual review and correction

### Storage and Management
- Creating and maintaining personal data profiles
- Storing previously filled forms as templates
- Updating profiles with new information
- Ensuring data privacy and security

## Workflow

### Step 1: Data Extraction
1. **Upload Resume**: Provide resume in PDF, Word, or text format
2. **Upload Previous Forms**: Provide examples of previously filled forms
3. **Extract Data**: Process documents to create structured data profile

### Step 2: Form Analysis
1. **Upload Target Form**: Provide the form that needs to be filled
2. **Analyze Form**: Identify fields and their requirements
3. **Map Fields**: Match form fields to extracted data

### Step 3: Data Transfer
1. **Auto-fill Form**: Transfer matched data to form fields
2. **Review and Edit**: Manually review and correct any fields
3. **Finalize**: Complete the form with any additional information

## Usage Examples

### Example 1: Job Application
- **Request**: "帮我自动填写这份工作申请表，使用我的简历和之前填过的申请表"
- **Process**: Resume analysis → Form analysis → Field mapping → Auto-filling → Review

### Example 2: Registration Form
- **Request**: "使用我的个人资料自动填写这份注册表格"
- **Process**: Data profile loading → Form analysis → Field mapping → Auto-filling → Review

### Example 3: Scholarship Application
- **Request**: "使用我的简历和成绩单自动填写这份奖学金申请表"
- **Process**: Multi-document analysis → Form analysis → Field mapping → Auto-filling → Review

## Scripts

### form_parser.py
- Parses different types of forms to identify fields
- Handles various form formats and structures
- Creates structured representation of form fields

### resume_analyzer.py
- Extracts structured data from resumes
- Identifies key sections and information
- Creates comprehensive data profile

### data_mapper.py
- Maps resume data to form fields with confidence scoring
- Handles field name variations and synonyms
- Extracts nested data from resume sections
- Generates detailed mapping reports
- Handles special cases like name splitting and address parsing

### form_filler.py
- Automatically fills form fields with mapped data
- Supports multiple form formats (text, HTML, PDF, Word)
- Validates filled forms for completeness
- Generates previews of filled forms
- Handles field-specific formatting
- Supports batch filling of multiple forms
- Creates reusable form templates

### fill_word_form_final_complete.py
- Specialized script for Word document form filling
- Automatically identifies label cells and adjacent data cells in tables
- Correctly handles table cell relationships - fills data in adjacent cells, not in label cells
- Adapts to different form structures without hardcoding
- Processes both tables and paragraphs for comprehensive filling
- Provides detailed logging and debugging information
- Includes fallback mechanisms for complex form structures

## References

### data_extraction.md
- Resume parsing best practices
- Form field identification techniques
- Data normalization standards
- Handling different document formats

### field_mapping.md
- Common field name variations and synonyms
- Cross-field validation rules
- Conditional field handling
- Data formatting requirements

### privacy_security.md
- Data handling best practices
- Secure storage guidelines
- Information redaction techniques
- Compliance with data protection regulations

## Assets

### templates/
- Example resume templates for testing
- Sample forms in different formats
- Field mapping examples

### profiles/
- Sample data profiles extracted from resumes
- Previously filled form examples
- Field mapping configurations
