
from django.urls import path

from empapp.views import home,Postdata,all,search,updatedata,getdatas,updatedatas,deleted,addimage,image,allp

urlpatterns = [
    path("emp",home),
    path("Postdata",Postdata),
    path("all",all),
    path("search",search),
    path("updatedata",updatedata),
    path("getdatas/<id>",getdatas),
    path("updatedatas",updatedatas),
    path("deleted",deleted),
    path("addimage",addimage),
    path("image",image),
    path("allp",allp),
]