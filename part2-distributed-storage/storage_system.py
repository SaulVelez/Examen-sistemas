from pymongo import MongoClient
import random
import string
import time


class DistributedStorage:
    def __init__(self):
        # Conexiones a los dos nodos MongoDB en Docker
        self.nodes = {
            "node1": MongoClient("mongodb://localhost:27017/")["db_node1"],
            "node2": MongoClient("mongodb://localhost:27018/")["db_node2"],
        }
        print("Conectado a nodos MongoDB distribuidos.")

    def insert_document(self, data):
        """Inserta documento distribuyéndolo entre nodos"""
        # Distribución simple por hash del ID
        node_key = "node1" if hash(data["_id"]) % 2 == 0 else "node2"
        self.nodes[node_key]["collection"].insert_one(data)
        print(f"Documento {data['_id']} insertado en {node_key}")

    def find_document(self, document_id):
        """Busca documento en todos los nodos"""
        for node_name, db in self.nodes.items():
            result = db["collection"].find_one({"_id": document_id})
            if result:
                print(f"Documento {document_id} encontrado en {node_name}")
                return result
        print(f"Documento {document_id} no encontrado en ningún nodo.")
        return None

    def get_stats(self):
        """Muestra estadísticas de distribución"""
        stats = {}
        for node_name, db in self.nodes.items():
            count = db["collection"].count_documents({})
            stats[node_name] = count
        total = sum(stats.values())
        print("\nDistribución de documentos:")
        for node, count in stats.items():
            print(f"- {node}: {count} documentos ({count/total*100:.1f}%)")
        return stats


def generate_random_doc(n=100):
    """Genera documentos de prueba"""
    docs = []
    for i in range(n):
        doc = {
            "_id": f"doc_{i}",
            "name": ''.join(random.choices(string.ascii_uppercase, k=5)),
            "value": random.randint(1, 1000),
            "timestamp": time.time()
        }
        docs.append(doc)
    return docs


if __name__ == "__main__":
    storage = DistributedStorage()

    print("\nInsertando documentos distribuidos")
    documents = generate_random_doc(100)
    for doc in documents:
        storage.insert_document(doc)

    print("\nBuscando documento de prueba")
    storage.find_document("doc_42")

    print("\nMostrando estadísticas")
    storage.get_stats()
