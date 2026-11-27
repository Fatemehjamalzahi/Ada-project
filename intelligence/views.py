from rest_framework.response import Response
from rest_framework.views import APIView

from common.permissions import IsCompanyMember

from .services import get_executive_overview


class ExecutiveOverviewAPIView(APIView):

    permission_classes = [
        IsCompanyMember,
    ]

    def get(self, request):

        company = (
            request.user
            .employee_profile
            .company
        )

        overview = get_executive_overview(
            company=company
        )

        return Response(
            overview
        )