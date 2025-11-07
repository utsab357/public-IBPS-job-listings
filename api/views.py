import os
import csv
from django.conf import settings
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework import status, permissions, authentication
from rest_framework.views import APIView

# Path to your CSV data file
DATA_PATH = os.path.join(settings.BASE_DIR, 'data', 'ibps_jobs.csv')


# ---------------- LOGIN API ----------------
@api_view(['POST'])
@permission_classes([permissions.AllowAny])
@authentication_classes([])
def login_view(request):
    """
    Login endpoint that accepts both JSON and form-urlencoded input.
    Returns an authentication token if credentials are valid.
    """
    # Get username and password from either JSON or form-data
    username = request.data.get('username') or request.POST.get('username')
    password = request.data.get('password') or request.POST.get('password')

    # Debug log to check what we received
    print(f"🧩 Received login: username={username}, password={password}")

    # Authenticate user
    user = authenticate(username=username, password=password)

    if user is not None:
        token, _ = Token.objects.get_or_create(user=user)
        print(f"✅ Authenticated: {username}")
        return Response({'token': token.key}, status=status.HTTP_200_OK)
    else:
        print(f"❌ Invalid credentials for username: {username}")
        return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)


# ---------------- JOBS LIST API ----------------
class JobsListView(APIView):
    """
    Returns a list of IBPS jobs from the local CSV file.
    Only accessible with a valid token.
    """
    permission_classes = [permissions.IsAuthenticated]
    authentication_classes = [authentication.TokenAuthentication]

    def get(self, request):
        jobs = []

        if os.path.exists(DATA_PATH):
            with open(DATA_PATH, newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    jobs.append({
                        "Job Title": row.get("Job Title", ""),
                        "Location": row.get("Location", ""),
                        "Post/Publish Date": row.get("Post/Publish Date", ""),
                        "Detail Link": row.get("Detail Link", ""),
                    })
        else:
            return Response(
                {"detail": "CSV not found. Run: python manage.py scrape_ibps"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(jobs, status=status.HTTP_200_OK)
