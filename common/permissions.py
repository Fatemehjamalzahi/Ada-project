from rest_framework.permissions import BasePermission


class IsCompanyMember(BasePermission):
    """
    User must belong to a company through Employee profile.
    """

    message = "کاربر به هیچ شرکتی متصل نیست."

    def has_permission(self, request, view):

        if not request.user:
            return False

        if not request.user.is_authenticated:
            return False

        return hasattr(
            request.user,
            "employee_profile",
        )

class IsSameCompany(BasePermission):
    """
    Prevent users from accessing another company's data.
    """

    message = "شما به اطلاعات این شرکت دسترسی ندارید."

    def has_object_permission(
        self,
        request,
        view,
        obj,
    ):

        user_company = (
            request.user
            .employee_profile
            .company
        )

        return obj.company_id == user_company.id