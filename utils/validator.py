import pandas as pd
import io

def validate_file(uploaded_file):
    """
    Validates the uploaded file to ensure it's a valid CSV or Excel file,
    contains readable data, and is related to Saree data.
    
    Returns:
        tuple: (bool, str, dataframe or None) - (is_valid, error_message, dataframe)
    """
    if uploaded_file is None:
        return False, "No file uploaded.", None
    
    file_name = uploaded_file.name
    file_extension = file_name.split('.')[-1].lower()
    
    if file_extension not in ['csv', 'xlsx', 'xls']:
        return False, f"Unsupported file type: .{file_extension}. Please upload CSV or Excel files only.", None
    
    try:
        # Read a small portion to check validity
        if file_extension == 'csv':
            if uploaded_file.size == 0:
                return False, "The uploaded CSV file is empty.", None
            
            try:
                # Use try-except for decoding issues
                df = pd.read_csv(uploaded_file)
            except UnicodeDecodeError:
                uploaded_file.seek(0)
                try:
                    df = pd.read_csv(uploaded_file, encoding='latin1')
                except Exception as e:
                    return False, f"Could not decode CSV. Error: {str(e)}", None
            except Exception as e:
                return False, f"Error parsing CSV: {str(e)}", None
                
        else: # Excel
            if uploaded_file.size == 0:
                return False, "The uploaded Excel file is empty.", None
            try:
                df = pd.read_excel(uploaded_file)
            except Exception as e:
                return False, f"Error parsing Excel: {str(e)}", None

        # Post-parsing validation
        if df.empty:
            return False, "The file contains no data rows.", None
            
        if len(df.columns) == 0:
            return False, "The file has no columns.", None
            
        # ── Saree-specific Validation ─────────────────────────────────
        # Looking for 'saree' or 'sari' in columns OR data content
        saree_keywords = ['saree', 'sari', 'cloth', 'fabric', 'dress', 'apparel', 'sales']
        # Check column names
        column_match = any(any(kw in str(col).lower() for kw in saree_keywords) for col in df.columns)
        
        # Check content (sample first 100 rows for performance)
        content_match = False
        text_cols = df.select_dtypes(include=['object', 'category']).columns
        if not column_match and not text_cols.empty:
            sample_df = df.head(100).astype(str)
            content_match = sample_df.apply(lambda col: col.str.contains('saree|sari', case=False, na=False)).any().any()
        
        if not (column_match or content_match):
            return False, "❌ Data Error: This file does not appear to contain Saree-related data. Only Saree datasets can be uploaded.", None

        # Success
        return True, "Success", df

    except Exception as e:
        return False, f"Validation error: {str(e)}", None
