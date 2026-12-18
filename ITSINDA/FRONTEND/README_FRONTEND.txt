ITSINDASAVE FRONTEND TEMPLATE PACK

Copy the templates/ and static/ folders into your existing project root's frontend/ folder.

IMPORTANT:
1. This is a Django server-rendered frontend. It does not use React or APIs.
2. Your Django settings.py must point TEMPLATES DIRS to:
   BASE_DIR / "FRONTEND" / "templates"
   and STATICFILES_DIRS to:
   [BASE_DIR / "FRONTEND" / "static"]
   This assumes BASE_DIR is the ITSINDA directory containing manage.py.
3. The public URL names expected by navbar/footer are:
   public:home, public:about, public:features, public:how_it_works, public:contact.
   Create these views and URL patterns, or change the names to match your project.
4. Account templates expect:
   accounts:register, accounts:login, accounts:logout, accounts:profile,
   accounts:edit_profile, accounts:change_password.
5. The dashboard template expects a view that supplies total_groups, total_savings,
   active_loans, pending_loans, and recent_transactions. Missing values display as zero.
6. Contact form is currently visual only (action="#"). Connect it to a Django view before use.
7. The sidebar routes /groups/, /savings/, /loans/, /transactions/, and
   /notifications/ require login and currently display placeholder pages until
   those features are implemented.
8. Put your own logo.png and hero.png into static/images/. If hero.png is absent,
   the homepage displays a designed placeholder.
9. If you use a custom Django form, add CSS classes or widgets for styling as desired.
10. Run: python manage.py check
    Then: python manage.py runserver
