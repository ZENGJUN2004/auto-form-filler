# Field Mapping Guidelines

## Common Field Name Variations and Synonyms

### Personal Information

#### Name Fields
- **Primary Variations**: Full Name, First Name, Last Name, Middle Name, Given Name, Family Name
- **Synonyms**: Full Name, First Name, Last Name, Middle Initial, Surname, Forename
- **Handling**: Normalize to consistent format (First Last), handle hyphenated names

#### Contact Fields
- **Primary Variations**: Email Address, Phone Number, Mobile Phone, Home Phone, Work Phone
- **Synonyms**: Email, Phone, Cell Phone, Telephone, Contact Number
- **Handling**: Validate email format, normalize phone numbers

#### Address Fields
- **Primary Variations**: Street Address, City, State, ZIP Code, Country
- **Synonyms**: Address, Street, Town, Province, Postcode, Zip
- **Handling**: Normalize address components, handle international formats

### Education

#### Institution Fields
- **Primary Variations**: School Name, College Name, University Name, Institution
- **Synonyms**: Educational Institution, Alma Mater, School
- **Handling**: Standardize institution names, handle abbreviations

#### Degree Fields
- **Primary Variations**: Degree, Degree Type, Major, Minor, Field of Study
- **Synonyms**: Academic Degree, Area of Study, Specialization
- **Handling**: Map degree types to standard categories, handle international degrees

#### Graduation Fields
- **Primary Variations**: Graduation Date, Expected Graduation, Graduation Year
- **Synonyms**: Date of Graduation, Completion Date, Grad Year
- **Handling**: Normalize date formats, handle expected vs completed

### Work Experience

#### Employment Fields
- **Primary Variations**: Company Name, Job Title, Position, Employment Dates, Start Date, End Date
- **Synonyms**: Employer, Organization, Role, Job, Dates Employed
- **Handling**: Standardize company names, validate date ranges

#### Responsibility Fields
- **Primary Variations**: Job Description, Responsibilities, Duties, Achievements
- **Synonyms**: Work Duties, Job Responsibilities, Key Achievements
- **Handling**: Extract relevant information, prioritize achievements

### Skills

#### Skill Fields
- **Primary Variations**: Skills, Technical Skills, Soft Skills, Certifications
- **Synonyms**: Competencies, Abilities, Qualifications
- **Handling**: Map to skill taxonomies, handle proficiency levels

## Cross-Field Validation Rules

### Date Consistency
- **Rules**: Start dates must be before end dates, education dates should precede work experience
- **Validation**: Check date order, flag inconsistencies
- **Resolution**: Prompt user for clarification, use contextual analysis

### Logical Consistency
- **Rules**: Job titles should match responsibilities, education level should match job requirements
- **Validation**: Check for logical mismatches, flag inconsistencies
- **Resolution**: Suggest corrections, ask for verification

### Format Consistency
- **Rules**: Phone numbers should follow consistent format, dates should use same style
- **Validation**: Check formatting consistency, flag variations
- **Resolution**: Normalize formats, preserve user preferences

### Completeness Validation
- **Rules**: Required fields must be filled, dependent fields should be completed if applicable
- **Validation**: Check for missing required fields, flag incompleteness
- **Resolution**: Prompt for missing information, suggest defaults

## Conditional Field Handling

### Dependent Fields

#### Employment Status
- **If Employed**: Show current employer, job title, salary fields
- **If Unemployed**: Show last employer, reason for leaving fields
- **If Student**: Show educational institution, expected graduation fields

#### Marital Status
- **If Married**: Show spouse information, dependents fields
- **If Single**: Hide spouse and dependents fields

#### Education Level
- **If College Graduate**: Show degree, major, GPA fields
- **If High School Graduate**: Show high school name, graduation year fields

### Dynamic Fields

#### Experience-Based
- **Years of Experience**: Show different fields based on experience level
- **Industry Experience**: Show industry-specific fields based on background

#### Role-Based
- **Management Role**: Show team size, budget responsibility fields
- **Technical Role**: Show technical skills, certification fields

## Data Formatting Requirements

### Text Formatting
- **Names**: Proper case, consistent order
- **Addresses**: Standard format, abbreviations where appropriate
- **Descriptions**: Clear, concise, bullet points where applicable

### Numeric Formatting
- **Phone Numbers**: Consistent formatting, country codes where applicable
- **Dates**: Standardized format (YYYY-MM-DD), consistent style
- **Numbers**: Consistent decimal separators, currency symbols where applicable

### Structured Data
- **Skills**: Categorized by type, with proficiency levels
- **Experience**: Chronological order, consistent formatting
- **Education**: Reverse chronological order, degree levels clearly indicated

## Field Mapping Techniques

### Rule-Based Mapping
- **Description**: Use predefined rules to map fields based on keywords and patterns
- **Advantages**: Fast, deterministic, easy to understand
- **Limitations**: Less flexible for unstructured data, requires maintenance

### Machine Learning Mapping
- **Description**: Use ML models to learn field mappings from examples
- **Advantages**: Adapts to new formats, handles unstructured data
- **Limitations**: Requires training data, may be less predictable

### Hybrid Approach
- **Description**: Combine rule-based and ML approaches for optimal results
- **Advantages**: Balance of speed and flexibility, handles edge cases
- **Implementation**: Use rules for common cases, ML for complex mappings

## Confidence Scoring

### Scoring Methodology
- **Rule-Based Confidence**: Based on number of matching rules, keyword strength
- **ML-Based Confidence**: Based on model probability, feature importance
- **Hybrid Confidence**: Weighted combination of rule and ML scores

### Thresholds
- **High Confidence**: >80% - Auto-fill without review
- **Medium Confidence**: 50-80% - Auto-fill with review
- **Low Confidence**: <50% - Skip auto-fill, ask user

### Feedback Integration
- **User Corrections**: Learn from user edits to improve future mappings
- **Confidence Adjustment**: Adjust confidence scores based on user feedback
- **Continuous Learning**: Update mapping rules and ML models based on feedback

## Mapping Examples

### Example 1: Job Application

#### Resume Fields → Application Fields
- **Full Name** → **Applicant Name**
- **Email Address** → **Email**
- **Phone Number** → **Phone**
- **Work Experience** → **Employment History**
- **Education** → **Educational Background**
- **Skills** → **Skills and Qualifications**

### Example 2: Registration Form

#### Resume Fields → Registration Fields
- **Full Name** → **Name**
- **Email Address** → **Email**
- **Phone Number** → **Contact Number**
- **Address** → **Mailing Address**
- **Education Level** → **Highest Education**
- **Occupation** → **Current Job**

### Example 3: Scholarship Application

#### Resume Fields → Scholarship Fields
- **Full Name** → **Applicant Name**
- **Email Address** → **Email**
- **Education** → **Academic Background**
- **GPA** → **Grade Point Average**
- **Extracurricular Activities** → **Activities and Honors**
- **Essay** → **Personal Statement**

## Best Practices

### Mapping Strategy
- **Start with Common Fields**: Map easily identifiable fields first
- **Handle Variations**: Account for different naming conventions
- **Prioritize Accuracy**: Focus on high-value fields first
- **Iterate and Improve**: Learn from mapping results, refine rules

### User Experience
- **Transparency**: Show users how fields are mapped
- **Control**: Allow users to override auto-filled values
- **Feedback**: Collect user input to improve mappings
- **Efficiency**: Minimize user input while maximizing accuracy

### Technical Implementation
- **Modular Design**: Separate extraction, mapping, and filling components
- **Extensible Architecture**: Support new field types and formats
- **Performance Optimization**: Handle large documents efficiently
- **Error Handling**: Gracefully handle missing or ambiguous data

## Conclusion

Effective field mapping is critical for successful automatic form filling. By understanding common field variations, implementing robust validation rules, and using appropriate mapping techniques, the auto-form-filler skill can accurately match and transfer data between resumes and forms.

The key to success lies in balancing automation with human oversight, continuously learning from user feedback, and adapting to new document formats and field types. With a well-designed field mapping system, the auto-form-filler skill can significantly reduce the time and effort required for repetitive form filling tasks.