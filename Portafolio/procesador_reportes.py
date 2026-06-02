import pandas as pd
import matplotlib.pyplot as plt

try:
    # 1. Cargar el archivo CSV
    df = pd.read_csv('ventas.csv')
    print("¡Datos cargados con éxito!\n")
    
    # 2. Procesamiento de datos
    df['Total_Venta'] = df['Unidades'] * df['Precio_Unitario']
    ingresos_totales = df['Total_Venta'].sum()
    total_unidades = df['Unidades'].sum()
    
    # Agrupación por categoría
    ventas_por_categoria = df.groupby('Categoria')['Total_Venta'].sum().sort_values(ascending=False)
    
    # 3. Mostrar en consola
    print("=========================================")
    print("       RESUMEN GENERAL DE VENTAS        ")
    print("=========================================")
    print(f"Ingresos Totales: ${ingresos_totales:,.2f}")
    print(f"Total de Unidades Vendidas: {total_unidades}")
    print("=========================================\n")
    
    # 4. EXPORTAR A EXCEL
    # Creamos un archivo de Excel nuevo llamado 'reporte_final.xlsx'
    # Guardamos el análisis de categorías en una hoja interna
    ventas_por_categoria.to_excel('reporte_final.xlsx', sheet_name='Ventas por Categoria')
    print("¡Archivo 'reporte_final.xlsx' generado con éxito!")
    
    # 5. GENERAR GRÁFICO ESTADÍSTICO
    # Creamos un gráfico de barras con los datos agrupados
    ventas_por_categoria.plot(kind='bar', color='darkblue', edgecolor='black')
    
    # Le sumamos estética al gráfico (títulos y etiquetas)
    plt.title('Ganancias Totales por Categoría de Producto', fontsize=14, fontweight='bold')
    plt.xlabel('Categorías', fontsize=12)
    plt.ylabel('Ingresos ($)', fontsize=12)
    plt.xticks(rotation=45) # Rota los nombres para que se lean bien
    plt.tight_layout() # Ajusta los márgenes automáticamente
    
    # Guardamos el gráfico como una imagen PNG
    plt.savefig('grafico_rendimiento.png', dpi=300)
    print("¡Gráfico 'grafico_rendimiento.png' guardado con éxito!")
    
    # Muestra el gráfico en una ventana emergente
    plt.show()

except FileNotFoundError:
    print("Error: No se encontró el archivo 'ventas.csv'. Asegurate de guardarlo en la misma carpeta.")