import json
from django.http import JsonResponse


class SimpleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        print("Before the request process")

        request_body = json.loads(request.body)
        if request_body["name"] == "BSD" and request.method == "PUT":
            return JsonResponse({"message": "Secret name entered"})

        response = self.get_response(request)

        print("After the response")

        return response

    def process_view(self, request, view_func, view_args, view_kwargs):

        param_id = view_kwargs.get("id")

        if param_id == "100":
            return JsonResponse({"error": "This is a forbidden ID"})

    def process_exception(self, request, exception):
        return JsonResponse({"error": "An exception occurred"})
