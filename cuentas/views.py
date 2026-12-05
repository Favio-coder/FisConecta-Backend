from rest_framework import generics, permissions

from .serializers import RegistroEstudianteSerializer, UsuarioSerializer


class RegistroView(generics.CreateAPIView):
    #Post
    serializer_class = RegistroEstudianteSerializer
    permission_classes = [permissions.AllowAny]


class MeView(generics.RetrieveUpdateAPIView):
    #Get y Patch
    serializer_class = UsuarioSerializer
    http_method_names = ["get", "patch"]

    def get_object(self):
        return self.request.user