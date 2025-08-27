
from django.contrib import admin
from django.urls import path, include
from escola.views import CursoViewSet, EstudanteViewSet, MatriculaViewSet, ListaMatriculasEstudanteViewSet, ListaMatriculaCursoViewSet
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'estudantes', EstudanteViewSet)
router.register(r'cursos', CursoViewSet)
router.register(r'matriculas', MatriculaViewSet)

# router.register('estudantes', EstudanteViewSet, basename='estudantes')
# router.register('cursos', CursoViewSet, basename='cursos')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
    path('estudantes/<int:pk>/matriculas/', ListaMatriculasEstudanteViewSet.as_view(), name='lista-matriculas-estudante'),
    path('cursos/<int:pk>/matriculas/', ListaMatriculaCursoViewSet.as_view(), name='lista-estudantes-matriculados-curso'),
]
urlpatterns += router.urls
