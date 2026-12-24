# Billing System

A simple and modern **Billing and Invoice Management System** built with Python and Django. This project allows users to manage invoices through a clean interface with an Emerald Green theme.

## Features

- Dashboard / Home page
- View customer information
- Create new invoices
- Display all invoices
- Update existing invoices
- Delete invoices with confirmation
- Modern and responsive user interface
- Emerald Green theme
- Django Class-Based Views (CBVs)

## Technologies Used

-**Backend: Python, Django**
-**Frontend: HTML, CSS**
-**Database: SQLite**
-**Version Control: Git and GitHub**

## Project Structure

```text
Billing-System/
│
├── invoices/
│   ├── migrations/
│   ├── static/
│   │   └── style.css
│   ├── templates/
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── invoices.html
│   │   ├── add_invoice.html
│   │   ├── update_invoice.html
│   │   ├── delete_invoice.html
│   │   └── cust_name.html
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── mysite/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Screenshots

Here are project screenshots to showcase the user interface.
### Home Page
![Home Page](screenshots/home.png)

### Invoice List
![Invoice List](screenshots/invoice_list.png)

### Add Invoice
![Add Invoice](screenshots/add_invoice.png)

### Update Invoice
![Update Invoice](screenshots/update_invoice.png)

### Delete Invoice
![Delete Invoice](screenshots/delete_invoice.png)

## Customer Information
![Customer Informations](screenshots/customer_list.png)

### Admin Panel
![Admin Panel](screenshots/admin_panel.png)


## Future Improvements

- User authentication and authorization
- PDF invoice generation
- Invoice search and filtering
- Payment status tracking
- Dashboard analytics
- Online deployment

## Author

@bloodylight1

## License

This project is available for educational purposes.
