import multiprocessing
import threading
import time
import random


class TaskProcessor:
    def __init__(self, counter):
        self.tasks_completed = counter
        self.lock = threading.Lock()

    def process_task(self, task_id, difficulty):
        """Simula procesamiento de tarea con diferente dificultad"""
        print(f"Iniciando tarea {task_id} con dificultad {difficulty}")
        time.sleep(difficulty * 0.2)
        print(f"Tarea {task_id} completada")

    def _thread_worker(self, task_id, difficulty):
        """Ejecución con hilos"""
        self.process_task(task_id, difficulty)
        with self.lock:
            self.tasks_completed.value += 1

    def run_with_threads(self, tasks):
        """Ejecutar tareas usando hilos"""
        print("\n--- Ejecutando con HILOS ---")
        self.tasks_completed.value = 0
        start_time = time.time()

        threads = []
        for task_id, difficulty in enumerate(tasks):
            t = threading.Thread(target=self._thread_worker, args=(task_id, difficulty))
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        elapsed = time.time() - start_time
        print(f"Tareas completadas (threads): {self.tasks_completed.value}")
        print(f"Tiempo total (threads): {elapsed:.2f} segundos")
        return elapsed

    @staticmethod
    def _process_worker(task_id, difficulty, counter):
        """Ejecución con procesos"""
        time.sleep(difficulty * 0.2)
        with counter.get_lock():
            counter.value += 1

    def run_with_processes(self, tasks):
        """Ejecutar tareas usando procesos"""
        print("\n--- Ejecutando con PROCESOS ---")
        self.tasks_completed.value = 0
        start_time = time.time()

        processes = []
        for task_id, difficulty in enumerate(tasks):
            p = multiprocessing.Process(
                target=TaskProcessor._process_worker,
                args=(task_id, difficulty, self.tasks_completed)
            )
            processes.append(p)
            p.start()

        for p in processes:
            p.join()

        elapsed = time.time() - start_time
        print(f"Tareas completadas (procesos): {self.tasks_completed.value}")
        print(f"Tiempo total (procesos): {elapsed:.2f} segundos")
        return elapsed


if __name__ == "__main__":
    multiprocessing.set_start_method("spawn")  # 🔑 Importante en Windows
    counter = multiprocessing.Value('i', 0)
    processor = TaskProcessor(counter)

    tasks = [random.randint(1, 5) for _ in range(20)]
    time_threads = processor.run_with_threads(tasks)
    time_processes = processor.run_with_processes(tasks)

    print("\n--- ANÁLISIS ---")
    if time_threads < time_processes:
        print("Los hilos fueron más eficientes (menos overhead).")
    else:
        print("Los procesos fueron más eficientes (mejor para tareas CPU-bound).")
