class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    # agregar elemento al final
    def enqueue(self, data):
        new_node = Node(data)

        if self.rear is None:
            self.front = self.rear = new_node
            return

        self.rear.next = new_node
        self.rear = new_node

    # eliminar solo el primero (FIFO)
    def dequeue(self):
        if self.front is None:
            print("La cola está vacía")
            return

        eliminado = self.front.data
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        print("Elemento eliminado:", eliminado)

    # mostrar cola
    def show_queue(self):
        temp = self.front

        if temp is None:
            print("La cola está vacía")
            return

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


cola = Queue()

# agregar nodos iniciales
cantidad = int(input("¿Cuántos nodos quieres agregar a la cola? "))

for i in range(cantidad):
    valor = input(f"Ingrese el valor del nodo {i+1}: ")
    cola.enqueue(valor)

while True:
    print("\nMENU")
    print("1. Agregar nodo (enqueue)")
    print("2. Eliminar primer nodo (dequeue)")
    print("3. Mostrar cola")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        valor = input("Valor del nodo: ")
        cola.enqueue(valor)

    elif opcion == "2":
        cola.dequeue()

    elif opcion == "3":
        cola.show_queue()

    elif opcion == "4":
        break

    else:
        print("Opción inválida")