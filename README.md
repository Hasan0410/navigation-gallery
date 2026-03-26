# Navigation Gallery (Django)

A simple Django-based image gallery app featuring:

- Image upload (staff-only)
- Search by image title
- Static pages: artist, exhibitions, contact
- Optional external image URL support
- Metadata: category + creation timestamp

## Models

- `Image` with fields:
  - `title`, `category`
  - `image` (upload) / `image_url` (external)
  - `created_at`

## Views

- `index`: latest images, search (`?q=`)
- `upload`: form for staff to add an image
- `artist`, `exhibitions`, `contact`: static pages

## Setup

1. Create and activate virtualenv:
   - Windows: `python -m venv .venv` / `.venv\Scripts\activate`
2. Install Django and dependencies:
   - `pip install django pillow`
3. Apply migrations:
   - `python manage.py migrate`
4. Create superuser (optional for staff upload):
   - `python manage.py createsuperuser`
5. Run server:
   - `python manage.py runserver`
6. Open http://127.0.0.1:8000/

## Media files

- Uploaded images are saved in `media/gallery/`.
- In development, Django serves media when `DEBUG=True`.

## Notes

- `gallery/views.py` uses `user_passes_test(lambda u: u.is_staff)` for upload.
- Search uses `Image.objects.filter(title__icontains=query)`.

