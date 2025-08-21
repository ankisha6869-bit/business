from django.http import JsonResponse
 
def api_success(data=None, message="Success", status=200):
    response = {
        "success": True,
        "status": status,
        "message": message,
    }
    if data is not None:
        response["data"] = data
    return JsonResponse(response, status=status)
 
def api_error(message="Error", error=None, status=400, errors=None):
    response = {
        "success": False,
        "status": status,
        "message": message,
        "error": error or message,
    }
    if errors:
        response["errors"] = errors
    return JsonResponse(response, status=status)
 
def api_invalid_json():
    return api_error(
        message="Invalid JSON data",
        error="The request contains malformed JSON",
        status=400
    )
 
def api_method_not_allowed(allowed_methods):
    return api_error(
        message=f"Method not allowed. Allowed: {', '.join(allowed_methods)}",
        status=405
    )
 
def api_validation_error(errors):
    first_error = list(errors.values())[0] if errors else "Validation failed"
    return api_error(
        message=first_error,
        errors=errors,
        status=400  
    )
 
def api_server_error(error="Internal server error"):
    return api_error(
        message="Server error occurred",
        error=error,
        status=500
    )
 
def api_not_found(message="Not found"):
    return api_error(
        message=message,
        status=404
    )  