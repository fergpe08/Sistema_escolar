
from modulos.alumno import alumno  
from modulos.profesor import profesor
from modulos.usuarios import usuario
from modulos.inscripcion import inscripcion
from modulos.materias import materia

print("--- REGISTRO DEL SISTEMA ESCOLAR ---\n")

alumno1 = alumno("Fernanda Rivas Muñoz", "A202601", 95, "Grupo A")
alumno1.mostrar_datos()
print("-" * 40)

profesor1 = profesor("JOSE ANTONIO BARAJAS BAEZ", "JoseAntonio19", "Sistemas", 10.0)
profesor1.mostrar_datos()
print("-" * 40)

usuario1 = usuario("admin_juan", "ClaveSegura123", "Administrador")
usuario1.mostrar_datos()
print("-" * 40)

inscripcion1 = inscripcion("A202601", "Programación POO", "PROFE_SIST01", "Grupo A")
inscripcion1.mostrar_datos()
print("-" * 40)


materia1 = materia("Estructura de Datos", "ED005")
materia1.mostrar_datos()
print("-" * 40)