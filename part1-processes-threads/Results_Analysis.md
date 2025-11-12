## Análisis de Resultados – Parte 1: Procesamiento Distribuido

Se ejecutaron 20 tareas con dificultad aleatoria entre 1 y 5, comparando el rendimiento del procesamiento con hilos y procesos.

## Resultados de ejecución
Tareas completadas (threads): 20
Tiempo total (threads): 1.02 segundos

Tareas completadas (procesos): 20
Tiempo total (procesos): 2.89 segundos

## Interpretación
- Los hilos fueron significativamente más rápidos, mostrando un menor tiempo total de ejecución.  
- El resultado era esperado, ya que las tareas simuladas son basadas en 'sleep', donde el uso de threads evita el overhead de crear múltiples procesos.  
- Los procesos, aunque más lentos en este caso, son preferibles cuando las tareas son CPU-bound, ya que permiten aprovechar múltiples núcleos del procesador sin las limitaciones del GIL (Global Interpreter Lock).

## Sincronización y seguridad
- Se utilizó un 'threading.Lock' para evitar condiciones de carrera en el incremento del contador compartido entre hilos.  
- En los procesos, se empleó multiprocessing.Value con su respectivo lock de memoria compartida para sincronizar el contador global de tareas completadas.

## Conclusión
Los resultados demuestran que:
- Hilos tienen mejor rendimiento para tareas ligeras o I/O-bound.  
- Procesos son la mejor opción para tareas intensivas en CPU.  
El uso de locks y memoria compartida asegura consistencia en ambos enfoques y evita errores de concurrencia.
