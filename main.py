import matplotlib.pyplot as plt
import matplotlib.patches as patches

def draw_rocket():
    fig, ax = plt.subplots(figsize=(8, 8))
    
    ax.set_facecolor('white') 
    ax.grid(True, linestyle='--', alpha=0.7, color='silver')
    
    body = patches.Rectangle((4, 6), 2, 4, linewidth=2, edgecolor='black', facecolor='silver', label='1. Persegi Panjang')
    ax.add_patch(body)
    
    window = patches.Circle((5, 8.5), 0.6, linewidth=2, edgecolor='black', facecolor='lightskyblue', label='2. Lingkaran')
    ax.add_patch(window)
    
    nose = patches.Polygon([[4, 10], [6, 10], [5, 12.5]], closed=True, linewidth=2, edgecolor='black', facecolor='crimson', label='3. Segitiga')
    ax.add_patch(nose)
    
    nozzle = patches.Polygon([[4.3, 6], [5.7, 6], [6, 5], [4, 5]], closed=True, linewidth=2, edgecolor='black', facecolor='dimgray', label='4. Trapesium')
    ax.add_patch(nozzle)
    
    flame = patches.Ellipse((5, 3.5), width=1.5, height=3, linewidth=2, edgecolor='black', facecolor='gold', label='5. Elips')
    ax.add_patch(flame)
    
    wing_left = patches.Polygon([[4, 6], [4, 8], [2.5, 5.5]], closed=True, linewidth=2, edgecolor='black', facecolor='crimson')
    wing_right = patches.Polygon([[6, 6], [6, 8], [7.5, 5.5]], closed=True, linewidth=2, edgecolor='black', facecolor='crimson')
    ax.add_patch(wing_left)
    ax.add_patch(wing_right)

    ax.set_xlim(1, 9)
    ax.set_ylim(0, 13)
    ax.set_aspect('equal')
    ax.set_title('Visualisasi Roket (5 Bentuk Geometri)', fontsize=16, fontweight='bold', color='black', pad=20)
    
    ax.legend(loc='upper right', bbox_to_anchor=(1.35, 1), borderaxespad=0.)
    
    plt.savefig('screenshot_roket.png', bbox_inches='tight', dpi=300)
    
    plt.show()

if __name__ == "__main__":
    draw_rocket()