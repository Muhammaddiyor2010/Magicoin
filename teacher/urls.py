from django.db.models.expressions import UUID
from django.urls import path
from .views import t_students, teacher_login, addcoin, group

urlpatterns = [
    path('teacher_login/', teacher_login, name="teacher_login"),
    path('addcoin/<uuid:id>', addcoin, name="addcoin"),
    path("group/<uuid:id>", group, name="group"),
    path("students/<uuid:id>", t_students, name="t_students"),
    
    # removed redundant/incorrect group_detail path (group view requires an id)






    # path('logout/', teacher_logout, name="teacher_logout"),
]
