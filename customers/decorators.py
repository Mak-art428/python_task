from django.contrib.auth.decorators import user_passes_test


def admin_required(view_func):
    return user_passes_test(
        lambda user: user.is_authenticated and user.is_staff,
        login_url='login_page'
    )(view_func)


def distributor_required(view_func):
    return user_passes_test(
        lambda user: (
            user.is_authenticated
            and not user.is_staff
            and hasattr(user, 'distributor_profile')
        ),
        login_url='login_page'
    )(view_func)