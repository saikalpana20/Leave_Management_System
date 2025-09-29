# leave_requests/leave_processor.py

import os
from .models import LeaveRequest
from nltk.sentiment.vader import SentimentIntensityAnalyzer


# Initialize the sentiment analyzer
analyzer = SentimentIntensityAnalyzer()

def process_reason_for_category(reason):
    """Categorizes the reason based on keywords."""
    reason_lower = reason.lower()
    if "fever" in reason_lower or "sick" in reason_lower or "illness" in reason_lower:
        return "Sick Leave"
    elif "vacation" in reason_lower or "trip" in reason_lower or "holiday" in reason_lower:
        return "Vacation"
    elif "emergency" in reason_lower or "family matter" in reason_lower or "urgent" in reason_lower:
        return "Personal"
    else:
        return "Other"

def decide_status_with_ai(sentiment_score, confidence_score, document_status):
    """
    Decides the final leave request status based on AI scores and document validation.
    """
    # Rule 1: If the document is invalid, the request is rejected immediately.
    if document_status == 'Invalid':
        return 'Rejected'
    
    # Rule 2: High Confidence and Positive Sentiment -> Approved
    if confidence_score > 0.8 and sentiment_score > 0.3:
        return 'Approved'
    
    # Rule 3: High Confidence and Negative Sentiment -> Rejected
    elif confidence_score > 0.8 and sentiment_score < -0.3:
        return 'Rejected'
    
    # Rule 4: All other cases, including successful document validation with no strong sentiment, go to Pending for manual review.
    else:
        return 'Pending'

def check_attendance_impact(num_days):
    """
    Calculates dynamic attendance impact based on leave duration.
    """
    try:
        num_days = int(num_days)
    except (ValueError, TypeError):
        return "Attendance impact could not be calculated."

    if num_days <= 3:
        return f"Attendance impact is minimal. Leave duration is {num_days} days."
    elif num_days <= 7:
        return f"This leave will have a moderate impact. Leave duration is {num_days} days."
    else:
        return f"This leave will have a significant impact. Leave duration is {num_days} days."

def validate_document(document):
    """
    Simulates an automated document validation process using keywords.
    """
    if not document:
        return 'Invalid'

    file_name = document.name.lower()
    
    # Simulate a successful OCR scan by checking for keywords
    if 'medical' in file_name or 'prescription' in file_name or 'doctor' in file_name:
        return 'Validated'
    
    # A generic file goes to pending
    return 'Pending'

def process_leave_request(leave_request):
    """
    Main function to process and analyze the entire leave request.
    """
    # 1. Process text-based fields dynamically
    sentiment_result = analyzer.polarity_scores(leave_request.reason_text)
    leave_request.sentiment_score = sentiment_result['compound']
    leave_request.confidence_score = min(1.0, abs(leave_request.sentiment_score) + 0.5)
    leave_request.category = process_reason_for_category(leave_request.reason_text)
    leave_request.attendance_impact = check_attendance_impact(leave_request.num_days)
    
    # 2. Process document-based field dynamically using the automated function
    leave_request.document_validation_status = validate_document(leave_request.document)

    # 3. Decide the final status based on all dynamic data
    leave_request.status = decide_status_with_ai(
        leave_request.sentiment_score,
        leave_request.confidence_score,
        leave_request.document_validation_status
    )
    
    leave_request.save()
    return leave_request
