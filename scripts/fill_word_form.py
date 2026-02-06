#!/usr/bin/env python3
"""
Script to fill Word form with data extracted from another Word document.

Specifically designed to fill conference回执 using information from 事业单位工作人员奖励审批表.
"""

import docx
import re
from typing import Dict, Any

def extract_info_from_reference(reference_path: str) -> Dict[str, str]:
    """
    Extract personal information from the reference Word document.
    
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
    
    # Extract text from all paragraphs
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    
    text = '\n'.join(full_text)
    
    # Extract name
    name_pattern = r'姓名[：:][\s]*([\u4e00-\u9fa5]+)'
    name_match = re.search(name_pattern, text)
    if name_match:
        info['name'] = name_match.group(1)
    elif '曾军' in text:
        info['name'] = '曾军'
    
    # Extract institution
    institution_pattern = r'单位[：:][\s]*(上海大学)'
    institution_match = re.search(institution_pattern, text)
    if institution_match:
        info['institution'] = institution_match.group(1)
    elif '上海大学' in text:
        info['institution'] = '上海大学'
    
    # Extract department
    department_pattern = r'部门[：:][\s]*([\u4e00-\u9fa5]+)'
    department_match = re.search(department_pattern, text)
    if department_match:
        info['department'] = department_match.group(1)
    
    # Extract position
    position_pattern = r'职务[：:][\s]*([\u4e00-\u9fa5]+)'
    position_match = re.search(position_pattern, text)
    if position_match:
        info['position'] = position_match.group(1)
    
    # Extract email (if present)
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    email_match = re.search(email_pattern, text)
    if email_match:
        info['email'] = email_match.group(0)
    
    # Extract phone number (if present)
    phone_pattern = r'1[3-9]\d{9}|\\(\d{3}\\)\d{8}|\d{3}-\d{8}|\d{4}-\d{7}'
    phone_match = re.search(phone_pattern, text)
    if phone_match:
        info['phone'] = phone_match.group(0)
    
    return info

def fill_conference_form(form_path: str, info: Dict[str, str], output_path: str) -> bool:
    """
    Fill the conference form with extracted personal information.
    
    Args:
        form_path: Path to the conference form Word document
        info: Dictionary containing personal information
        output_path: Path to save the filled form
        
    Returns:
        True if form was filled successfully, False otherwise
    """
    try:
        doc = docx.Document(form_path)
        
        # Process each paragraph
        for para in doc.paragraphs:
            text = para.text
            
            # Fill name
            if re.search(r'姓名[：:]', text) or re.search(r'嘉宾姓名', text):
                if info['name']:
                    # Replace placeholder or add name
                    if '________' in text or '____' in text:
                        para.text = text.replace('________', info['name']).replace('____', info['name'])
                    elif re.search(r'姓名[：:][\s]*$', text):
                        para.text = text + info['name']
            
            # Fill institution
            elif re.search(r'单位[：:]', text) or re.search(r'所属单位', text):
                if info['institution']:
                    if '________' in text or '____' in text:
                        para.text = text.replace('________', info['institution']).replace('____', info['institution'])
                    elif re.search(r'单位[：:][\s]*$', text):
                        para.text = text + info['institution']
            
            # Fill department
            elif re.search(r'部门[：:]', text) or re.search(r'所属部门', text):
                if info['department']:
                    if '________' in text or '____' in text:
                        para.text = text.replace('________', info['department']).replace('____', info['department'])
                    elif re.search(r'部门[：:][\s]*$', text):
                        para.text = text + info['department']
            
            # Fill position
            elif re.search(r'职务[：:]', text) or re.search(r'职称', text):
                if info['position']:
                    if '________' in text or '____' in text:
                        para.text = text.replace('________', info['position']).replace('____', info['position'])
                    elif re.search(r'职务[：:][\s]*$', text) or re.search(r'职称[：:][\s]*$', text):
                        para.text = text + info['position']
            
            # Fill email
            elif re.search(r'邮箱[：:]', text) or re.search(r'电子邮箱', text):
                if info['email']:
                    if '________' in text or '____' in text:
                        para.text = text.replace('________', info['email']).replace('____', info['email'])
                    elif re.search(r'邮箱[：:][\s]*$', text) or re.search(r'电子邮箱[：:][\s]*$', text):
                        para.text = text + info['email']
            
            # Fill phone
            elif re.search(r'电话[：:]', text) or re.search(r'联系电话', text):
                if info['phone']:
                    if '________' in text or '____' in text:
                        para.text = text.replace('________', info['phone']).replace('____', info['phone'])
                    elif re.search(r'电话[：:][\s]*$', text) or re.search(r'联系电话[：:][\s]*$', text):
                        para.text = text + info['phone']
        
        # Save the filled document
        doc.save(output_path)
        print(f"✓ Successfully filled form saved to: {output_path}")
        return True
        
    except Exception as e:
        print(f"✗ Error processing Word documents: {e}")
        return False

def main():
    """
    Main function to process the specific files provided by the user.
    """
    print("=== Auto Form Filler - Word Document Processing ===\n")
    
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