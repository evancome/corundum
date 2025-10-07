#!/usr/bin/env python3
"""
Image Generator Script

This script can generate various types of images using matplotlib.
It provides options for creating different visualizations including:
- Mathematical plots
- Data visualizations
- Geometric patterns
- Abstract art
- Charts and graphs
"""

import argparse
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import os
import random
from datetime import datetime


def create_mathematical_plot(output_path):
    """Create a mathematical visualization with multiple functions."""
    fig, ax = plt.subplots(1, 1, figsize=(10, 8))
    
    x = np.linspace(-10, 10, 1000)
    
    # Plot various mathematical functions
    ax.plot(x, np.sin(x), label='sin(x)', linewidth=2, color='blue')
    ax.plot(x, np.cos(x), label='cos(x)', linewidth=2, color='red')
    ax.plot(x, np.tan(x), label='tan(x)', linewidth=2, color='green', alpha=0.7)
    ax.plot(x, np.exp(-x**2/10), label='Gaussian', linewidth=2, color='purple')
    
    ax.set_title('Mathematical Functions', fontsize=16, fontweight='bold')
    ax.set_xlabel('x', fontsize=12)
    ax.set_ylabel('y', fontsize=12)
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.set_ylim(-5, 5)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()


def create_geometric_pattern(output_path):
    """Create a geometric pattern with circles and polygons."""
    fig, ax = plt.subplots(1, 1, figsize=(10, 10))
    
    # Create a colorful geometric pattern
    colors = ['red', 'blue', 'green', 'yellow', 'purple', 'orange', 'pink', 'cyan']
    
    for i in range(8):
        for j in range(8):
            x = i * 1.2
            y = j * 1.2
            
            # Randomly choose shape
            if random.random() < 0.5:
                # Circle
                circle = patches.Circle((x, y), 0.4, 
                                      facecolor=random.choice(colors), 
                                      alpha=0.7, edgecolor='black', linewidth=2)
                ax.add_patch(circle)
            else:
                # Square
                square = patches.Rectangle((x-0.4, y-0.4), 0.8, 0.8,
                                         facecolor=random.choice(colors),
                                         alpha=0.7, edgecolor='black', linewidth=2)
                ax.add_patch(square)
    
    ax.set_xlim(-0.5, 9.5)
    ax.set_ylim(-0.5, 9.5)
    ax.set_aspect('equal')
    ax.set_title('Geometric Pattern', fontsize=16, fontweight='bold')
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()


def create_data_visualization(output_path):
    """Create a data visualization with bar charts and scatter plots."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Bar chart
    categories = ['A', 'B', 'C', 'D', 'E', 'F']
    values = np.random.randint(10, 100, len(categories))
    colors = plt.cm.viridis(np.linspace(0, 1, len(categories)))
    
    bars = ax1.bar(categories, values, color=colors, alpha=0.8, edgecolor='black')
    ax1.set_title('Sample Data Distribution', fontsize=14, fontweight='bold')
    ax1.set_ylabel('Values')
    ax1.grid(True, alpha=0.3)
    
    # Add value labels on bars
    for bar, value in zip(bars, values):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                str(value), ha='center', va='bottom', fontweight='bold')
    
    # Scatter plot
    n_points = 100
    x = np.random.randn(n_points)
    y = 2 * x + np.random.randn(n_points) * 0.5
    colors_scatter = np.random.rand(n_points)
    
    scatter = ax2.scatter(x, y, c=colors_scatter, cmap='plasma', alpha=0.7, s=50)
    ax2.set_title('Correlation Analysis', fontsize=14, fontweight='bold')
    ax2.set_xlabel('X values')
    ax2.set_ylabel('Y values')
    ax2.grid(True, alpha=0.3)
    
    # Add colorbar
    plt.colorbar(scatter, ax=ax2, label='Intensity')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()


def create_abstract_art(output_path):
    """Create abstract art using random patterns and colors."""
    fig, ax = plt.subplots(1, 1, figsize=(12, 12))
    
    # Create a canvas
    canvas = np.zeros((100, 100, 3))
    
    # Add random colored patches
    for _ in range(50):
        x = random.randint(0, 99)
        y = random.randint(0, 99)
        size = random.randint(5, 20)
        color = [random.random(), random.random(), random.random()]
        
        for i in range(max(0, x-size), min(100, x+size)):
            for j in range(max(0, y-size), min(100, y+size)):
                if (i-x)**2 + (j-y)**2 <= size**2:
                    canvas[i, j] = color
    
    # Add some noise
    noise = np.random.random((100, 100, 3)) * 0.3
    canvas = np.clip(canvas + noise, 0, 1)
    
    ax.imshow(canvas, interpolation='bilinear')
    ax.set_title('Abstract Art', fontsize=16, fontweight='bold')
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()


def create_3d_visualization(output_path):
    """Create a 3D visualization."""
    fig = plt.figure(figsize=(12, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Generate 3D data
    u = np.linspace(0, 2 * np.pi, 50)
    v = np.linspace(0, np.pi, 50)
    x = 10 * np.outer(np.cos(u), np.sin(v))
    y = 10 * np.outer(np.sin(u), np.sin(v))
    z = 10 * np.outer(np.ones(np.size(u)), np.cos(v))
    
    # Create surface plot
    surf = ax.plot_surface(x, y, z, cmap='viridis', alpha=0.8, linewidth=0)
    
    # Add some random points
    n_points = 20
    x_points = np.random.uniform(-10, 10, n_points)
    y_points = np.random.uniform(-10, 10, n_points)
    z_points = np.random.uniform(-10, 10, n_points)
    ax.scatter(x_points, y_points, z_points, c='red', s=50, alpha=0.8)
    
    ax.set_title('3D Visualization', fontsize=16, fontweight='bold')
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()


def create_fractal_pattern(output_path):
    """Create a fractal-like pattern."""
    fig, ax = plt.subplots(1, 1, figsize=(10, 10))
    
    # Create a Mandelbrot-like set
    def mandelbrot(c, max_iter=100):
        z = 0
        for n in range(max_iter):
            if abs(z) > 2:
                return n
            z = z*z + c
        return max_iter
    
    # Define the region to plot
    xmin, xmax = -2, 1
    ymin, ymax = -1.5, 1.5
    
    # Create grid
    width, height = 800, 800
    x = np.linspace(xmin, xmax, width)
    y = np.linspace(ymin, ymax, height)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    
    # Calculate Mandelbrot set
    Z = np.zeros_like(C, dtype=float)
    for i in range(width):
        for j in range(height):
            Z[j, i] = mandelbrot(C[j, i])
    
    # Plot
    im = ax.imshow(Z, extent=[xmin, xmax, ymin, ymax], cmap='hot', origin='lower')
    ax.set_title('Fractal Pattern (Mandelbrot Set)', fontsize=16, fontweight='bold')
    ax.set_xlabel('Real')
    ax.set_ylabel('Imaginary')
    
    plt.colorbar(im, ax=ax, label='Iterations')
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()


def main():
    parser = argparse.ArgumentParser(description='Generate various types of images')
    parser.add_argument('-t', '--type', type=str, 
                       choices=['math', 'geometric', 'data', 'abstract', '3d', 'fractal', 'all'],
                       default='all', help='Type of image to generate')
    parser.add_argument('-o', '--output', type=str, default='.', 
                       help='Output directory (default: current directory)')
    parser.add_argument('-p', '--prefix', type=str, default='image',
                       help='Prefix for output files (default: image)')
    
    args = parser.parse_args()
    
    # Create output directory if it doesn't exist
    os.makedirs(args.output, exist_ok=True)
    
    # Set random seed for reproducible results
    random.seed(42)
    np.random.seed(42)
    
    # Generate images based on type
    if args.type == 'all':
        types = ['math', 'geometric', 'data', 'abstract', '3d', 'fractal']
    else:
        types = [args.type]
    
    for img_type in types:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = os.path.join(args.output, f"{args.prefix}_{img_type}_{timestamp}.png")
        
        print(f"Generating {img_type} image: {output_path}")
        
        try:
            if img_type == 'math':
                create_mathematical_plot(output_path)
            elif img_type == 'geometric':
                create_geometric_pattern(output_path)
            elif img_type == 'data':
                create_data_visualization(output_path)
            elif img_type == 'abstract':
                create_abstract_art(output_path)
            elif img_type == '3d':
                create_3d_visualization(output_path)
            elif img_type == 'fractal':
                create_fractal_pattern(output_path)
            
            print(f"✓ Successfully created: {output_path}")
            
        except Exception as e:
            print(f"✗ Error creating {img_type} image: {e}")
    
    print(f"\nImage generation complete! Check the '{args.output}' directory for results.")


if __name__ == '__main__':
    main()