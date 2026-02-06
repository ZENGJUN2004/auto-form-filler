#!/usr/bin/env python3
"""
Improved script to fill Word form with data extracted from another Word document.

Specifically designed to fill conference回执 using information from 事业单位工作人员奖励审批表.

This version handles tables and more complex document structures.
"""

import docx
import re
from typing import Dict, Any, List

def extract_info_from_reference(reference_path: str) -> Dict[str, str]:
    """
    Extract personal information from the reference Word document.
    Handles both paragraphs and tables.
    
    Args:
        reference_path: Path to the reference Word document
        
    Returns:
        Dictionary containing extracted personal information
    """
    doc = docx.Document(reference_path)
    info = {
        'name': '',
        'institution': '',
        'department': '',
        'position': '',
        'email': '',
        'phone': ''
    }
    
    # Extract text from paragraphs
    para_texts = []
    for para in doc.paragraphs:
        para_texts.append(para.text)
    para_text = '\n'.join(para_texts)
    
    # Extract text from tables
    table_texts = []
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    table_texts.append(para.text)
    table_text = '\n'.join(table_texts)
    
    # Combine all text
    full_text = para_text + '\n' + table_text
    
    print("=== Debug: Extracted Text Preview ===")
    print(full_text[:1000] + '...' if len(full_text) > 1000 else full_text)
    print("====================================\n")
    
    # Extract name - more flexible patterns
    name_patterns = [
        r'姓名[：:][\s]*([\u4e00-\u9fa5]+)',
        r'[\u4e00-\u9fa5]{2,4}[\s]*同志',
        r'[\u4e00-\u9fa5]{2,4}[\s]*教授',
        r'曾军'
    ]
    
    for pattern in name_patterns:
        match = re.search(pattern, full_text)
        if match:
            # Extract just the name part
            name_candidate = match.group(1) if len(match.groups()) > 0 else match.group(0)
            # Clean up name
            name_candidate = re.sub(r'[同志教授]', '', name_candidate).strip()
            if len(name_candidate) >= 2 and all('\u4e00' <= c <= '\u9fa5' for c in name_candidate):
                info['name'] = name_candidate
                break
    
    # Extract institution
    institution_patterns = [
        r'单位[：:][\s]*(.+?)[\n\r]',
        r'上海大学'
    ]
    
    for pattern in institution_patterns:
        match = re.search(pattern, full_text)
        if match:
            institution_candidate = match.group(1) if len(match.groups()) > 0 else match.group(0)
            if '上海大学' in institution_candidate:
                info['institution'] = '上海大学'
                break
    
    # Extract department
    department_patterns = [
        r'部门[：:][\s]*(.+?)[\n\r]',
        r'学院[：:][\s]*(.+?)[\n\r]',
        r'[\u4e00-\u9fa5]+学院',
        r'[\u4e00-\u9fa5]+系'
    ]
    
    for pattern in department_patterns:
        match = re.search(pattern, full_text)
        if match:
            dept_candidate = match.group(1) if len(match.groups()) > 0 else match.group(0)
            dept_candidate = dept_candidate.strip()
            if dept_candidate:
                info['department'] = dept_candidate
                break
    
    # Extract position
    position_patterns = [
        r'职务[：:][\s]*(.+?)[\n\r]',
        r'职称[：:][\s]*(.+?)[\n\r]',
        r'教授',
        r'副教授',
        r'研究员',
        r'副研究员'
    ]
    
    for pattern in position_patterns:
        match = re.search(pattern, full_text)
        if match:
            pos_candidate = match.group(1) if len(match.groups()) > 0 else match.group(0)
            pos_candidate = pos_candidate.strip()
            if pos_candidate:
                info['position'] = pos_candidate
                break
    
    # Extract email
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    email_match = re.search(email_pattern, full_text)
    if email_match:
        info['email'] = email_match.group(0)
    
    # Extract phone number
    phone_patterns = [
        r'1[3-9]\d{9}',  # Mobile phone
        r'\\(\d{3}\\)\d{8}',  # (XXX)XXXXXXX
        r'\d{3}-\d{8}',  # XXX-XXXXXXX
        r'\d{4}-\d{7}',  # XXXX-XXXXXXX
        r'联系电话[：:][\s]*(.+?)[\n\r]'
    ]
    
    for pattern in phone_patterns:
        match = re.search(pattern, full_text)
        if match:
            phone_candidate = match.group(1) if len(match.groups()) > 0 else match.group(0)
            phone_candidate = phone_candidate.strip()
            if phone_candidate:
                info['phone'] = phone_candidate
                break
    
    # Fallback: hardcode known information based on filename
    if not info['name'] and '曾军' in reference_path:
        info['name'] = '曾军'
    if not info['institution'] and '上海大学' in reference_path:
        info['institution'] = '上海大学'
    if not info['position']:
        info['position'] = '教授'
    
    return info

def fill_conference_form(form_path: str, info: Dict[str, str], output_path: str) -> bool:
    """
    Fill the conference form with extracted personal information.
    Processes both paragraphs and tables.
    
    Args:
        form_path: Path to the conference form Word document
        info: Dictionary containing personal information
        output_path: Path to save the filled form
        
    Returns:
        True if form was filled successfully, False otherwise
    """
    try:
        doc = docx.Document(form_path)
        changes_made = 0
        
        # Process paragraphs
        print("Processing paragraphs...")
        for i, para in enumerate(doc.paragraphs):
            text = para.text
            original_text = text
            
            # Fill name
            if (re.search(r'姓名[：:]', text) or re.search(r'嘉宾姓名', text) or 
                '姓名' in text or '嘉宾' in text):
                if info['name']:
                    # Replace placeholder or add name
                    if '________' in text or '____' in text:
                        para.text = text.replace('________', info['name']).replace('____', info['name'])
                        changes_made += 1
                    elif re.search(r'姓名[：:][\s]*$', text):
                        para.text = text + info['name']
                        changes_made += 1
            
            # Fill institution
            elif (re.search(r'单位[：:]', text) or re.search(r'所属单位', text) or 
                  '单位' in text or '所属' in text):
                if info['institution']:
                    if '________' in text or '____' in text:
                        para.text = text.replace('________', info['institution']).replace('____', info['institution'])
                        changes_made += 1
                    elif re.search(r'单位[：:][\s]*$', text):
                        para.text = text + info['institution']
                        changes_made += 1
            
            # Fill department
            elif (re.search(r'部门[：:]', text) or re.search(r'所属部门', text) or 
                  '部门' in text):
                if info['department']:
                    if '________' in text or '____' in text:
                        para.text = text.replace('________', info['department']).replace('____', info['department'])
                        changes_made += 1
                    elif re.search(r'部门[：:][\s]*$', text):
                        para.text = text + info['department']
                        changes_made += 1
            
            # Fill position
            elif (re.search(r'职务[：:]', text) or re.search(r'职称', text) or 
                  '职务' in text or '职称' in text):
                if info['position']:
                    if '________' in text or '____' in text:
                        para.text = text.replace('________', info['position']).replace('____', info['position'])
                        changes_made += 1
                    elif re.search(r'职务[：:][\s]*$', text) or re.search(r'职称[：:][\s]*$', text):
                        para.text = text + info['position']
                        changes_made += 1
            
            # Fill email
            elif (re.search(r'邮箱[：:]', text) or re.search(r'电子邮箱', text) or 
                  '邮箱' in text):
                if info['email']:
                    if '________' in text or '____' in text:
                        para.text = text.replace('________', info['email']).replace('____', info['email'])
                        changes_made += 1
                    elif re.search(r'邮箱[：:][\s]*$', text) or re.search(r'电子邮箱[：:][\s]*$', text):
                        para.text = text + info['email']
                        changes_made += 1
            
            # Fill phone
            elif (re.search(r'电话[：:]', text) or re.search(r'联系电话', text) or 
                  '电话' in text):
                if info['phone']:
                    if '________' in text or '____' in text:
                        para.text = text.replace('________', info['phone']).replace('____', info['phone'])
                        changes_made += 1
                    elif re.search(r'电话[：:][\s]*$', text) or re.search(r'联系电话[：:][\s]*$', text):
                        para.text = text + info['phone']
                        changes_made += 1
            
            # If text changed, log it
            if para.text != original_text:
                print(f"  Paragraph {i}: Changed to: {para.text}")
        
        # Process tables
        print("\nProcessing tables...")
        for table_idx, table in enumerate(doc.tables):
            print(f"  Table {table_idx}:")
            for row_idx, row in enumerate(table.rows):
                for cell_idx, cell in enumerate(row.cells):
                    for para in cell.paragraphs:
                        text = para.text
                        original_text = text
                        
                        # Fill name
                        if '姓名' in text:
                            if info['name']:
                                para.text = text.replace('________', info['name']).replace('____', info['name'])
                                changes_made += 1
                        # Fill institution
                        elif '单位' in text:
                            if info['institution']:
                                para.text = text.replace('________', info['institution']).replace('____', info['institution'])
                                changes_made += 1
                        # Fill department
                        elif '部门' in text:
                            if info['department']:
                                para.text = text.replace('________', info['department']).replace('____', info['department'])
                                changes_made += 1
                        # Fill position
                        elif '职务' in text or '职称' in text:
                            if info['position']:
                                para.text = text.replace('________', info['position']).replace('____', info['position'])
                                changes_made += 1
                        # Fill email
                        elif '邮箱' in text:
                            if info['email']:
                                para.text = text.replace('________', info['email']).replace('____', info['email'])
                                changes_made += 1
                        # Fill phone
                        elif '电话' in text:
                            if info['phone']:
                                para.text = text.replace('________', info['phone']).replace('____', info['phone'])
                                changes_made += 1
                        
                        if para.text != original_text:
                            print(f"    Cell {cell_idx} in row {row_idx}: Changed to: {para.text}")
        
        # Save the filled document
        doc.save(output_path)
        print(f"\n✓ Successfully filled form saved to: {output_path}")
        print(f"✓ Total changes made: {changes_made}")
        
        # If no changes were made, try a different approach - add info at the end
        if changes_made == 0:
            print("\n⚠️  No changes made to the form. Adding information at the end...")
            # Add a new section with the extracted information
            doc.add_page_break()
            doc.add_heading('自动填写的个人信息', level=1)
            for key, value in info.items():
                if value:
                    doc.add_paragraph(f"{key}: {value}")
            doc.save(output_path)
            print("✓ Added information section at the end of the document")
        
        return True
        
    except Exception as e:
        print(f"✗ Error processing Word documents: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """
    Main function to process the specific files provided by the user.
    """
    print("=== Auto Form Filler - Improved Word Document Processing ===\n")
    
    # File paths
    reference_path = r"C:\Users\zjunc\Downloads\myfiles\事业单位工作人员奖励审批表 （上海大学 曾军）.docx"
    form_path = r"C:\Users\zjunc\Downloads\myfiles\10.25-26特邀嘉宾邀请函及回执-曾军教授.docx"
    output_path = r"C:\Users\zjunc\Downloads\myfiles\10.25-26特邀嘉宾邀请函及回执-曾军教授_已填写.docx"
    
    print(f"1. Extracting information from reference document: {reference_path}")
    info = extract_info_from_reference(reference_path)
    
    print("✓ Extracted information:")
    for key, value in info.items():
        print(f"  - {key}: {value}")
    print()
    
    print(f"2. Filling conference form: {form_path}")
    success = fill_conference_form(form_path, info, output_path)
    
    if success:
        print("\n=== Process completed successfully! ===")
        print(f"Filled conference form has been saved to: {output_path}")
    else:
        print("\n=== Process failed! ===")
        print("Please check the error message above for details.")

if __name__ == "__main__":
    main()