Examen Práctico – Sistemas Distribuidos

Este proyecto implementa dos componentes que demuestran los conceptos de los sistemas distribuidos:  

1. **Procesamiento distribuido** mediante hilos y procesos.  
2. **Almacenamiento distribuido** con MongoDB en contenedores Docker.

## Parte 1 – Procesamiento Distribuido

## Descripción
El objetivo de esta parte fue crear un sistema que procese múltiples tareas usando **procesos** e **hilos**, comparando su rendimiento y aplicando mecanismos de sincronización para evitar condiciones de carrera.

## Implementación
- Se emplearon las librerías threading y multiprocessing.
- Se utilizó threading.Lock() para sincronizar hilos.
- Se empleó multiprocessing.Value() para compartir un contador entre procesos.
- Se generaron 20 tareas con dificultad aleatoria (1–5).

## Resultados
Tareas completadas (threads): 20
Tiempo total (threads): 1.02 segundos

Tareas completadas (procesos): 20
Tiempo total (procesos): 2.89 segundos

## Análisis
- Los hilos fueron significativamente más rápidos, mostrando un menor tiempo total de ejecución.  
- El resultado era esperado, ya que las tareas simuladas son basadas en 'sleep', donde el uso de threads evita el overhead de crear múltiples procesos.  
- Los procesos, aunque más lentos en este caso, son preferibles cuando las tareas son CPU-bound, ya que permiten aprovechar múltiples núcleos del procesador sin las limitaciones del GIL (Global Interpreter Lock).

## Conclusión
Los resultados demuestran que:
- Hilos tienen mejor rendimiento para tareas ligeras o I/O-bound.  
- Procesos son la mejor opción para tareas intensivas en CPU.  
El uso de locks y memoria compartida asegura consistencia en ambos enfoques y evita errores de concurrencia.

## Parte 2 – Sistema de Almacenamiento Distribuido

## Descripción
Se implementó un sistema de almacenamiento distribuido que inserta y busca documentos entre dos nodos MongoDB, simulando una distribución automática de datos.

## Implementación
- Dos instancias MongoDB ejecutadas en contenedores Docker.
- Distribución automática de documentos mediante el hash del ID.
- Búsqueda distribuida consultando ambos nodos.
- Generación de 100 documentos aleatorios.

## Configuración de Docker
El entorno se orquesta con docker-compose.yml, el cual crea dos nodos MongoDB (mongo1, mongo2) y la aplicación Python.
Además, el Dockerfile define la imagen personalizada que ejecuta el script storage_system.py.

## Resultados
Distribución de documentos:
- node1: 47 documentos (47.0%)
- node2: 53 documentos (53.0%)

## Análisis
Los datos se distribuyeron casi equitativamente entre los nodos, demostrando un correcto balanceo mediante el hash del ID.
El sistema es capaz de buscar documentos en cualquiera de los nodos de forma transparente.
Esto evidencia los principios de escalabilidad horizontal y distribución de carga en sistemas de almacenamiento.

## Conclusión

- Distribución equilibrada entre nodos MongoDB.
- Búsqueda distribuida funcional.
- Escenario reproducible en Docker sin configuración compleja.
- Demostración práctica de los conceptos de replicación, particionamiento y consistencia eventual.