# WeCare

A Django web app I built in 2022 that connects people who want to donate with places that need help, such as children's homes.

- Donors sign up, browse venues, and add, change or delete their donations.
- Receivers (the places that need help) post requests with a date range and a description.
- Donors see all open requests and can respond with a donation.

Built with Python, Django 4.0, SQLite and Bootstrap 5.

## Run it locally

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cd donor
python manage.py migrate
python manage.py runserver
```

Set `DJANGO_SECRET_KEY` for anything other than local use.

## Screenshots

![Sign up](<Screenshot (384).png>)
![Log in](<Screenshot (385).png>)
![Add a donation](<Screenshot (381).png>)
![My donations](<Screenshot (382).png>)
![Donor requests](<Screenshot (383).png>)
