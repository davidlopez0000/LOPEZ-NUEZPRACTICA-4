# Importamos matplotlib para poder hacer gráficas
import matplotlib.pyplot as plt  

# Equipos que van a ir en el eje X
categories = ['Barcelona', 'Real Madrid', 'Villareal', 'Elche', 'Atletico Madrid']  

# Los valores que va a tener cada equipo (la altura de cada barra)
values = [19, 18, 16, 13, 12]  

# Los colores que va a tener cada barra
colors = ['green', 'blue', 'blue', 'blue', 'orange']  

# Aquí dibujamos la gráfica de barras con categorías, valores y colores
plt.bar(categories, values, color=colors)  

# Texto para el eje X
plt.xlabel('Categories')  

# Texto para el eje Y
plt.ylabel('Values')  

# El título que va arriba de la gráfica
plt.title('Colored Bar Graph')  

# Mostrar la gráfica en pantalla
plt.show()  
