#!/usr/bin/env python3
"""
Test script for the complete auto form filler workflow.

Demonstrates the full process from resume analysis to form filling.
"""

from resume_analyzer import ResumeAnalyzer
from form_parser import FormParser
from data_mapper import DataMapper
from form_filler import FormFiller

def main():
    """Test the complete auto form filler workflow."""
    print("=== Auto Form Filler - Complete Workflow Test ===\n")
    
    # Step 1: Analyze resume
    print("Step 1: Analyzing resume...")
    analyzer = ResumeAnalyzer()
    
    # Test resume content
    test_resume = """
    John Doe
    123 Main St, New York, NY 10001
    john.doe@example.com
    (555) 123-4567
    linkedin.com/in/johndoe
    
    Education
    University of Technology
    Bachelor of Science in Computer Science
    Graduation Date: May 2020
    GPA: 3.8/4.0
    
    Experience
    Tech Innovations Inc.
    Software Engineer
    June 2020 - Present
    - Developed web applications using React and Node.js
    - Implemented CI/CD pipelines with GitHub Actions
    - Led a team of 3 junior developers
    
    Skills
    Python, JavaScript, React, Node.js, AWS, Git, Docker
    
    Certifications
    AWS Certified Solutions Architect
    Google Cloud Professional Developer
    """
    
    # Analyze the resume
    resume_data = analyzer.analyze_resume(test_resume, 'text')
    profile = analyzer.create_comprehensive_profile(resume_data)
    
    print("✓ Resume analyzed successfully")
    print(f"  - Extracted personal information: {profile['personal']['name']}")
    print(f"  - Extracted education: {profile['education'][0]['institution']}")
    print(f"  - Extracted experience: {profile['experience'][0]['company']}")
    print(f"  - Extracted {len(profile['skills'])} skills")
    print(f"  - Extracted {len(profile['certifications'])} certifications")
    print()
    
    # Step 2: Parse form
    print("Step 2: Parsing form...")
    parser = FormParser()
    
    # Test form content
    test_form = """
    Job Application Form
    
    Personal Information
    Full Name: ____________
    Email Address: ____________
    Phone Number: ____________
    Address: ____________
    LinkedIn Profile: ____________
    
    Education Background
    School/University: ____________
    Degree Earned: ____________
    Field of Study: ____________
    Graduation Date: ____________
    
    Work Experience
    Current Company: ____________
    Job Title: ____________
    Employment Period: ____________
    
    Skills & Certifications
    Technical Skills: ____________
    Certifications: ____________
    """
    
    # Parse the form
    form_structure = parser.create_structured_representation(test_form, 'text')
    
    print("✓ Form parsed successfully")
    print(f"  - Identified {form_structure['field_count']} fields")
    print(f"  - Field types: {form_structure['field_types']}")
    print()
    
    # Step 3: Map data
    print("Step 3: Mapping resume data to form fields...")
    mapper = DataMapper()
    
    # Map resume data to form fields
    mapping_result = mapper.map_resume_to_form(profile, form_structure['fields'])
    
    # Generate mapping report
    mapping_report = mapper.generate_mapping_report(mapping_result)
    print("✓ Data mapping completed")
    print(f"  - Mapped fields: {len(mapping_result['mappings'])}")
    print(f"  - Unmapped fields: {len(mapping_result['unmapped_fields'])}")
    print(f"  - High confidence mappings: {mapping_result['confidence_summary']['high']}")
    print()
    
    # Step 4: Fill form
    print("Step 4: Filling form with mapped data...")
    filler = FormFiller()
    
    # Fill the form
    fill_result = filler.fill_form(test_form, 'text', mapping_result['mappings'])
    
    print("✓ Form filled successfully")
    print(f"  - Changes made: {len(fill_result['changes'])}")
    print()
    
    # Step 5: Validate filled form
    print("Step 5: Validating filled form...")
    validation = filler.validate_filled_form(fill_result['filled_content'], 'text')
    
    print("✓ Form validation completed")
    print(f"  - Validation status: {validation['status']}")
    print(f"  - Completeness: {validation['completeness']}%")
    if validation['issues']:
        print("  - Issues found:")
        for issue in validation['issues']:
            print(f"    * {issue}")
    print()
    
    # Step 6: Show results
    print("=== Final Results ===")
    print("\nFilled Form:")
    print(fill_result['filled_content'])
    
    # Show mapping report
    print("\nMapping Report:")
    print(mapping_report)
    
    print("\n=== Workflow completed successfully! ===")

if __name__ == "__main__":
    main()