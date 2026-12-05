from django.urls import path
from . import views


urlpatterns = [
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('reports/', views.reports_page, name='reports_page'),
    path('reports/download-pdf/', views.download_report_pdf, name='download_report_pdf'),
    path('customers/', views.customer_list, name='customer_list'), 

    path('customers/update/<int:id>/', views.update_customer, name='update_customer'),
    path('customers/delete/<int:id>/', views.delete_customer, name='delete_customer'),
    path('products/add/', views.add_product, name='add_product'),
    path('products/', views.product_list, name='product_list'),
    path('products/update/<int:id>/', views.update_product, name='update_product'),
    path('products/delete/<int:id>/', views.delete_product, name='delete_product'),
    path('invoices/create/', views.create_invoice, name='create_invoice'),

    path('invoices/', views.invoice_list, name='invoice_list'),
    path('invoices/<int:id>/', views.generate_invoice_pdf, name='generate_invoice_pdf'),
    path('invoices/preview/<int:id>/', views.preview_invoice, name='preview_invoice'),

    path('api/admin/register/', views.admin_register_api, name='admin_register_api'),
    path('register-admin/', views.admin_register_page, name='admin_register_page'),
    path('api/admin/forgot-password/', views.admin_forgot_password_api, name='admin_forgot_password_api'),

    path('api/admin/verify-otp/', views.admin_verify_otp_api, name='admin_verify_otp_api'),

    path('api/admin/reset-password/', views.admin_reset_password_api, name='admin_reset_password_api'),

    path('customers/', views.customer_list, name='customer_list'),

    path('customers/add/', views.add_customer, name='add_customer'),
    # Customer Registration API
    path('api/customer/register/', views.customer_register_api, name='customer_register_api'),

    # for QR-Decode
    path('decode-qr/', views.decode_qr, name='decode_qr'),


    # Admin Login API
path('api/admin/login/', views.admin_login_api, name='admin_login_api'),

# Distributor Login API
path('api/distributor/login/', views.distributor_login_api, name='distributor_login_api'),

path('api/logout/', views.logout_api, name='logout_api'),

path('qr-decode-page/', views.qr_decode_page, name='qr_decode_page'),

path('login/', views.login_page, name='login_page'),

path('api/distributor/register/',views.distributor_register_api,name='distributor_register_api'),

path('register-distributor/',views.distributor_register_page,name='distributor_register_page'),

path('distributor-dashboard/',views.distributor_dashboard,name='distributor_dashboard'),
]