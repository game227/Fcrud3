from django.urls import path
from .views import gadgets_create,gadgets_list,gadgets_detail,gadgets_update,gadgets_delete,Gadget_List_Create_Update_Delete

urlpatterns = [
    path('gadgets/', gadgets_list),
    path('gadgets/<int:pk>/', gadgets_detail),
    path('gadgets/create/', gadgets_create),
    path('gadgets/<int:pk>/update/', gadgets_update),
    path('gadgets/<int:pk>/delete/', gadgets_delete),
    path('gadgets/<int:pk>/crud/', Gadget_List_Create_Update_Delete),
]