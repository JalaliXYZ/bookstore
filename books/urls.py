from django.urls import path
from . import views
urlpatterns = [
    path('', views.BookListView.as_view(), name='BookListView'),
    path('<int:pk>', views.BookDetailView.as_view(), name='BookDetailView'),
    path('new/', views.BookCreateView.as_view(), name='BookCreateView'),
    path('<int:pk>/edit', views.BookUpdateView.as_view(), name='BookUpdateView'),
    path('<int:pk>/delete', views.BookDeleteView.as_view(), name='BookDeleteView'),
]
