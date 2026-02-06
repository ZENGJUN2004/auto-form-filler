#!/usr/bin/env python3
"""
Form Filler for Auto Form Filler

Automatically fills form fields with mapped data and generates completed forms.
"""

import re
from typing import Dict, Any, List, Optional

class FormFiller:
    """Automatically fills form fields with mapped data and generates completed forms."""
    
    def __init__(self):
        pass
    
    def fill_form(self, form_content: str, form_type: str, mappings: Dict[str, Any]) -> Dict[str, Any]:
        """Fill form with mapped data based on form type."""
        if form_type == 'pdf':
            return self._fill_pdf_form(form_content, mappings)
        elif form_type == 'word':
            return self._fill_word_form(form_content, mappings)
        elif form_type == 'html':
            return self._fill_html_form(form_content, mappings)
        elif form_type == 'text':
            return self._fill_text_form(form_content, mappings)
        else:
            raise ValueError(f"Unsupported form type: {form_type}")
    
    def _fill_text_form(self, form_content: str, mappings: Dict[str, Any]) -> Dict[str, Any]:
        """Fill plain text form."""
        filled_content = form_content
        changes = []
        
        # Replace placeholder fields with mapped values
        for field_name, mapping_info in mappings.items():
            value = mapping_info['value']
            
            # Handle different placeholder formats
            placeholder_patterns = [
                rf'{re.escape(field_name)}\s*[:：]\s*[_-]+',
                rf'{re.escape(field_name)}\s*[:：]\s*\(.*?\)',
                rf'{re.escape(field_name)}\s*[:：]\s*\[.*?\]',
                rf'{re.escape(field_name)}\s*[:：]\s*',
            ]
            
            for pattern in placeholder_patterns:
                if re.search(pattern, filled_content, re.IGNORECASE):
                    # Replace the placeholder with the value
                    filled_content = re.sub(pattern, f'{field_name}: {value}', filled_content, flags=re.IGNORECASE)
                    changes.append({
                        'field': field_name,
                        'old_value': 'placeholder',
                        'new_value': value
                    })
                    break
        
        return {
            'filled_content': filled_content,
            'changes': changes,
            'status': 'completed'
        }
    
    def _fill_html_form(self, form_content: str, mappings: Dict[str, Any]) -> Dict[str, Any]:
        """Fill HTML form."""
        filled_content = form_content
        changes = []
        
        # Fill input fields
        for field_name, mapping_info in mappings.items():
            value = mapping_info['value']
            
            # Create patterns for different input field formats
            # Pattern 1: <input name="field_name" ... value="...">
            input_pattern = rf'(<input[^>]+name=["\]{re.escape(field_name)}["\][^>]*?value=["\])([^"]*)(["\])'
            if re.search(input_pattern, filled_content, re.IGNORECASE):
                filled_content = re.sub(input_pattern, rf'\1{value}\3', filled_content, flags=re.IGNORECASE)
                changes.append({
                    'field': field_name,
                    'old_value': 'empty',
                    'new_value': value
                })
            
            # Pattern 2: <input name="field_name" ... placeholder="...">
            placeholder_pattern = rf'(<input[^>]+name=["\]{re.escape(field_name)}["\][^>]*?placeholder=["\])([^"]*)(["\])'
            if re.search(placeholder_pattern, filled_content, re.IGNORECASE):
                filled_content = re.sub(placeholder_pattern, rf'\1{value}\3', filled_content, flags=re.IGNORECASE)
                changes.append({
                    'field': field_name,
                    'old_value': 'placeholder',
                    'new_value': value
                })
        
        # Fill textarea fields
        for field_name, mapping_info in mappings.items():
            value = mapping_info['value']
            
            # Pattern: <textarea name="field_name">...</textarea>
            textarea_pattern = rf'(<textarea[^>]+name=["\]{re.escape(field_name)}["\][^>]*>)([\s\S]*?)(<\/textarea>)'
            if re.search(textarea_pattern, filled_content, re.IGNORECASE):
                filled_content = re.sub(textarea_pattern, rf'\1{value}\3', filled_content, flags=re.IGNORECASE)
                changes.append({
                    'field': field_name,
                    'old_value': 'empty',
                    'new_value': value
                })
        
        return {
            'filled_content': filled_content,
            'changes': changes,
            'status': 'completed'
        }
    
    def _fill_pdf_form(self, form_content: str, mappings: Dict[str, Any]) -> Dict[str, Any]:
        """Fill PDF form (simplified)."""
        # In practice, use PyPDF2 or similar for actual PDF form filling
        # This is a simplified implementation for demonstration
        filled_content = form_content
        changes = []
        
        for field_name, mapping_info in mappings.items():
            value = mapping_info['value']
            # Simple text replacement for PDF form fields
            if field_name in filled_content:
                # Replace the field value in PDF text representation
                filled_content = filled_content.replace(field_name, f'{field_name}: {value}')
                changes.append({
                    'field': field_name,
                    'old_value': 'empty',
                    'new_value': value
                })
        
        return {
            'filled_content': filled_content,
            'changes': changes,
            'status': 'completed'
        }
    
    def _fill_word_form(self, form_content: str, mappings: Dict[str, Any]) -> Dict[str, Any]:
        """Fill Word form (simplified)."""
        # In practice, use python-docx for actual Word form filling
        # This is a simplified implementation for demonstration
        filled_content = form_content
        changes = []
        
        for field_name, mapping_info in mappings.items():
            value = mapping_info['value']
            # Simple text replacement for Word form fields
            if field_name in filled_content:
                filled_content = filled_content.replace(field_name, f'{field_name}: {value}')
                changes.append({
                    'field': field_name,
                    'old_value': 'empty',
                    'new_value': value
                })
        
        return {
            'filled_content': filled_content,
            'changes': changes,
            'status': 'completed'
        }
    
    def validate_filled_form(self, filled_content: str, form_type: str) -> Dict[str, Any]:
        """Validate filled form for completeness."""
        validation = {
            'status': 'valid',
            'issues': [],
            'completeness': 100
        }
        
        # Check for remaining placeholders
        placeholder_patterns = [
            r'[_-]{3,}',  # Underscores or dashes
            r'\(.*?\)',    # Parentheses with content
            r'\[.*?\]',    # Brackets with content
        ]
        
        remaining_placeholders = 0
        total_checks = len(placeholder_patterns)
        
        for pattern in placeholder_patterns:
            if re.search(pattern, filled_content):
                remaining_placeholders += 1
                validation['issues'].append(f"Found remaining placeholder: {pattern}")
        
        # Calculate completeness
        if total_checks > 0:
            validation['completeness'] = int(((total_checks - remaining_placeholders) / total_checks) * 100)
        
        if remaining_placeholders > 0:
            validation['status'] = 'partial'
        
        return validation
    
    def generate_preview(self, filled_content: str, form_type: str) -> str:
        """Generate preview of filled form."""
        if form_type == 'html':
            # For HTML, return a simplified version
            preview = filled_content[:1000] + '...' if len(filled_content) > 1000 else filled_content
        elif form_type == 'text':
            # For text, return the first few lines
            lines = filled_content.split('\n')
            preview = '\n'.join(lines[:10]) + ('\n...' if len(lines) > 10 else '')
        else:
            # For other formats, return a simple preview
            preview = filled_content[:500] + '...' if len(filled_content) > 500 else filled_content
        
        return preview
    
    def handle_field_formatting(self, value: Any, field_type: str) -> str:
        """Handle field-specific formatting."""
        if field_type == 'email':
            # Ensure email is lowercase
            return str(value).lower()
        elif field_type == 'phone':
            # Remove non-digit characters except for +, (), and -
            cleaned = re.sub(r'[^0-9+\-()]', '', str(value))
            return cleaned
        elif field_type == 'date':
            # Ensure date is in MM/DD/YYYY format
            date_str = str(value)
            # Try to normalize different date formats
            if re.search(r'\d{4}[-/]\d{2}[-/]\d{2}', date_str):
                # YYYY-MM-DD or YYYY/MM/DD
                match = re.search(r'(\d{4})[-/](\d{2})[-/](\d{2})', date_str)
                if match:
                    return f"{match.group(2)}/{match.group(3)}/{match.group(1)}"
            elif re.search(r'\d{2}[-/]\d{2}[-/]\d{4}', date_str):
                # MM-DD-YYYY or MM/DD/YYYY
                match = re.search(r'(\d{2})[-/](\d{2})[-/](\d{4})', date_str)
                if match:
                    return f"{match.group(1)}/{match.group(2)}/{match.group(3)}"
            return date_str
        elif field_type == 'number':
            # Ensure value is numeric
            cleaned = re.sub(r'[^0-9.]', '', str(value))
            return cleaned
        elif field_type == 'textarea':
            # Ensure proper formatting for textarea
            return str(value).replace('\n', '\r\n')
        else:
            # Default formatting
            return str(value)
    
    def batch_fill_forms(self, forms: List[Dict[str, Any]], mappings: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Fill multiple forms with the same mappings."""
        results = []
        
        for form in forms:
            form_content = form['content']
            form_type = form['type']
            form_name = form.get('name', 'Form')
            
            result = self.fill_form(form_content, form_type, mappings)
            result['form_name'] = form_name
            results.append(result)
        
        return results
    
    def create_form_template(self, filled_content: str, form_type: str) -> Dict[str, Any]:
        """Create a reusable form template from filled form."""
        # Extract field-value pairs from filled form
        field_values = {}
        
        if form_type == 'text':
            # Extract fields from text form
            lines = filled_content.split('\n')
            for line in lines:
                if ':' in line:
                    field_part, value_part = line.split(':', 1)
                    field_name = field_part.strip()
                    value = value_part.strip()
                    if field_name and value:
                        field_values[field_name] = value
        
        template = {
            'form_type': form_type,
            'field_values': field_values,
            'created_date': '2024-01-01',  # In practice, use current date
            'template_name': 'Auto-generated template'
        }
        
        return template
    
    def compare_forms(self, original_form: str, filled_form: str, form_type: str) -> Dict[str, Any]:
        """Compare original and filled forms to identify changes."""
        changes = []
        
        if form_type == 'text':
            original_lines = original_form.split('\n')
            filled_lines = filled_form.split('\n')
            
            for i, (original_line, filled_line) in enumerate(zip(original_lines, filled_lines)):
                if original_line != filled_line:
                    changes.append({
                        'line': i + 1,
                        'original': original_line,
                        'filled': filled_line
                    })
        
        return {
            'changes': changes,
            'change_count': len(changes),
            'status': 'compared'
        }

def main():
    """Main function for testing."""
    filler = FormFiller()
    
    # Test text form filling
    test_text_form = """
    Application Form
    
    Full Name: ____________
    Email Address: ____________
    Phone Number: ____________
    School Name: ____________
    Degree: ____________
    Graduation Date: ____________
    """
    
    test_mappings = {
        'Full Name': {'value': 'John Doe'},
        'Email Address': {'value': 'john.doe@example.com'},
        'Phone Number': {'value': '(555) 123-4567'},
        'School Name': {'value': 'University of Example'},
        'Degree': {'value': 'Bachelor of Science'},
        'Graduation Date': {'value': 'May 2020'}
    }
    
    print("=== Testing Text Form Filling ===")
    text_result = filler.fill_form(test_text_form, 'text', test_mappings)
    print(text_result['filled_content'])
    print(f"Changes made: {len(text_result['changes'])}")
    
    # Test HTML form filling
    test_html_form = """
    <form>
        <input type="text" name="Full Name" placeholder="Full Name">
        <input type="email" name="Email Address" placeholder="Email Address">
        <input type="tel" name="Phone Number" placeholder="Phone Number">
        <textarea name="Address" placeholder="Address"></textarea>
    </form>
    """
    
    print("\n=== Testing HTML Form Filling ===")
    html_result = filler.fill_form(test_html_form, 'html', test_mappings)
    print(html_result['filled_content'])
    print(f"Changes made: {len(html_result['changes'])}")
    
    # Test validation
    print("\n=== Testing Form Validation ===")
    validation = filler.validate_filled_form(text_result['filled_content'], 'text')
    print(f"Validation status: {validation['status']}")
    print(f"Completeness: {validation['completeness']}%")
    if validation['issues']:
        print("Issues found:")
        for issue in validation['issues']:
            print(f"  - {issue}")

if __name__ == "__main__":
    main()