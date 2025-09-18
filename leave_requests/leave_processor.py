# leave_requests/leave_processor.py

# ... (your existing code for SentimentIntensityAnalyzer and other functions) ...

def check_attendance_impact(num_days):
    """
    Calculates dynamic attendance impact based on a hardcoded total.
    """
    # These are hardcoded values for a simple rule-based approach.
    # You can change them to fit your specific needs.
    MINIMAL_IMPACT_THRESHOLD = 3
    MODERATE_IMPACT_THRESHOLD = 7
    
    if num_days <= MINIMAL_IMPACT_THRESHOLD:
        return "Attendance impact is minimal. Leave duration is " + str(num_days) + " days."
    elif num_days <= MODERATE_IMPACT_THRESHOLD:
        return "This leave will have a moderate impact. Leave duration is " + str(num_days) + " days."
    else:
        return "This leave will have a significant impact. Leave duration is " + str(num_days) + " days."

def process_leave_request(leave_request):
    # ... (your existing code to set sentiment_score, confidence_score, and category) ...

    # Use AI-driven rules to decide the status
    # ... (your existing code to set leave_request.status) ...
    
    # Now, make the attendance impact dynamic
    impact_message = check_attendance_impact(leave_request.num_days)
    leave_request.attendance_impact = impact_message
    
    leave_request.save()

    return leave_request
# leave_requests/leave_processor.py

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

def decide_status_with_ai(sentiment_score, confidence_score):
    """
    Decides the leave request status based on AI scores.
    """
    # Rule 1: High Confidence and Positive Sentiment -> Approved
    if confidence_score > 0.8 and sentiment_score > 0.3:
        return 'Approved'
    
    # Rule 2: High Confidence and Negative Sentiment -> Rejected
    elif confidence_score > 0.8 and sentiment_score < -0.3:
        return 'Rejected'
        
    # Rule 3: Low Confidence (or neutral sentiment) -> Pending for manual review
    else:
        return 'Pending'

def process_leave_request(leave_request):
    """
    Main function to process and analyze the leave request.
    """
    # 1. Analyze the reason for sentiment dynamically
    sentiment_result = analyzer.polarity_scores(leave_request.reason_text)
    sentiment_score = sentiment_result['compound']

    # 2. Assign confidence based on sentiment strength
    confidence_score = min(1.0, abs(sentiment_score) + 0.5)

    # 3. Categorize the reason
    category = process_reason_for_category(leave_request.reason_text)
    
    # 4. Use AI-driven rules to decide the status
    ai_status = decide_status_with_ai(sentiment_score, confidence_score)

    # 5. Update the LeaveRequest model with the dynamic data
    leave_request.sentiment_score = sentiment_score
    leave_request.confidence_score = confidence_score
    leave_request.category = category
    leave_request.status = ai_status
    
    # A static message for now
    leave_request.attendance_impact = "Attendance impact is minimal."

    leave_request.save()

    return leave_request