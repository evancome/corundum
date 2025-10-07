#!/usr/bin/env python3
"""
Image Generation Script for Corundum Project

Copyright 2024, The Regents of the University of California.
All rights reserved.

Generates visualizations related to network performance and FPGA architecture.
"""

import argparse
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import os
from datetime import datetime


def generate_network_topology():
    """Generate a network topology diagram showing Corundum NIC architecture."""
    fig, ax = plt.subplots(1, figsize=(12, 8))
    
    # Define colors
    colors = {
        'host': '#4CAF50',
        'nic': '#2196F3', 
        'fpga': '#FF9800',
        'network': '#9C27B0',
        'connection': '#757575'
    }
    
    # Host system
    host_rect = patches.Rectangle((1, 6), 2, 1.5, linewidth=2, 
                                 edgecolor=colors['host'], facecolor=colors['host'], alpha=0.7)
    ax.add_patch(host_rect)
    ax.text(2, 6.75, 'Host System\n(CPU + Memory)', ha='center', va='center', fontweight='bold')
    
    # PCIe connection
    ax.arrow(3.2, 6.75, 1.6, 0, head_width=0.1, head_length=0.1, 
             fc=colors['connection'], ec=colors['connection'])
    ax.text(4, 7, 'PCIe Gen3', ha='center', va='bottom')
    
    # Corundum NIC
    nic_rect = patches.Rectangle((5, 5.5), 4, 2.5, linewidth=2,
                                edgecolor=colors['nic'], facecolor=colors['nic'], alpha=0.7)
    ax.add_patch(nic_rect)
    ax.text(7, 7.5, 'Corundum NIC', ha='center', va='center', fontweight='bold', fontsize=14)
    
    # FPGA components inside NIC
    fpga_components = [
        ('DMA Engine', 5.2, 7.2),
        ('Queue Mgr', 6.2, 7.2),
        ('TX Engine', 7.8, 7.2),
        ('RX Engine', 8.8, 7.2),
        ('PTP Clock', 5.2, 6.2),
        ('Scheduler', 6.2, 6.2),
        ('MAC/PHY', 7.8, 6.2),
        ('Statistics', 8.8, 6.2)
    ]
    
    for name, x, y in fpga_components:
        comp_rect = patches.Rectangle((x-0.3, y-0.2), 0.6, 0.4, linewidth=1,
                                     edgecolor=colors['fpga'], facecolor=colors['fpga'], alpha=0.5)
        ax.add_patch(comp_rect)
        ax.text(x, y, name, ha='center', va='center', fontsize=8)
    
    # Network connections
    for i, speed in enumerate(['10G', '25G', '100G']):
        y_pos = 4 - i * 0.8
        # Ethernet port
        port_rect = patches.Rectangle((9.2, y_pos-0.2), 0.6, 0.4, linewidth=1,
                                     edgecolor=colors['network'], facecolor=colors['network'], alpha=0.7)
        ax.add_patch(port_rect)
        ax.text(9.5, y_pos, f'{speed}\nEth', ha='center', va='center', fontsize=8, fontweight='bold')
        
        # Connection to NIC
        ax.arrow(9, 6.75, 0.15, y_pos-6.75+0.3, head_width=0.05, head_length=0.05,
                fc=colors['connection'], ec=colors['connection'])
        
        # Network cloud
        network_circle = patches.Circle((11, y_pos), 0.4, linewidth=1,
                                       edgecolor=colors['network'], facecolor=colors['network'], alpha=0.3)
        ax.add_patch(network_circle)
        ax.text(11, y_pos, 'Network', ha='center', va='center', fontsize=8)
        
        # Connection to network
        ax.arrow(9.8, y_pos, 0.8, 0, head_width=0.05, head_length=0.05,
                fc=colors['connection'], ec=colors['connection'])
    
    # Performance metrics boxes
    perf_metrics = [
        ('1000+ Queues', 1, 4),
        ('μs Latency', 1, 3.2),
        ('Line Rate', 1, 2.4),
        ('PTP Sync', 1, 1.6)
    ]
    
    for metric, x, y in perf_metrics:
        metric_rect = patches.Rectangle((x-0.4, y-0.3), 1.8, 0.6, linewidth=1,
                                       edgecolor='#607D8B', facecolor='#607D8B', alpha=0.3)
        ax.add_patch(metric_rect)
        ax.text(x+0.5, y, metric, ha='center', va='center', fontweight='bold')
    
    # Title and labels
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 9)
    ax.set_title('Corundum: Open-Source 100-Gbps FPGA NIC Architecture', fontsize=16, fontweight='bold', pad=20)
    ax.axis('off')
    
    # Add timestamp
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    ax.text(11.5, 0.5, f'Generated: {timestamp}', ha='right', va='bottom', fontsize=8, alpha=0.7)
    
    plt.tight_layout()
    return fig


def generate_performance_chart():
    """Generate a performance comparison chart."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Throughput comparison
    categories = ['10G NIC', '25G NIC', '100G NIC\n(Corundum)']
    throughput = [9.5, 24.2, 98.5]  # Gbps
    colors_perf = ['#FF6B6B', '#4ECDC4', '#45B7D1']
    
    bars1 = ax1.bar(categories, throughput, color=colors_perf, alpha=0.8)
    ax1.set_ylabel('Throughput (Gbps)')
    ax1.set_title('Network Throughput Comparison')
    ax1.set_ylim(0, 110)
    
    # Add value labels on bars
    for bar, value in zip(bars1, throughput):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{value} Gbps', ha='center', va='bottom', fontweight='bold')
    
    # Latency comparison
    latency = [15.2, 8.7, 3.1]  # microseconds
    bars2 = ax2.bar(categories, latency, color=colors_perf, alpha=0.8)
    ax2.set_ylabel('Latency (μs)')
    ax2.set_title('Network Latency Comparison')
    ax2.set_ylim(0, 20)
    
    # Add value labels on bars
    for bar, value in zip(bars2, latency):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{value} μs', ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    return fig


def generate_queue_utilization():
    """Generate a queue utilization heatmap."""
    fig, ax = plt.subplots(1, figsize=(10, 8))
    
    # Simulate queue utilization data (32x32 grid representing 1024 queues)
    np.random.seed(42)  # For reproducible results
    queue_data = np.random.beta(2, 5, (32, 32)) * 100  # Beta distribution for realistic utilization
    
    # Add some hotspots
    queue_data[10:15, 10:15] *= 1.8  # High utilization area
    queue_data[20:25, 5:10] *= 1.5   # Medium-high utilization area
    
    # Clip to 100%
    queue_data = np.clip(queue_data, 0, 100)
    
    im = ax.imshow(queue_data, cmap='plasma', interpolation='nearest', aspect='auto')
    
    # Colorbar
    cbar = ax.figure.colorbar(im, ax=ax)
    cbar.ax.set_ylabel('Queue Utilization (%)', rotation=-90, va="bottom")
    
    ax.set_title('Corundum NIC: Queue Utilization Heatmap (1024 Queues)', fontsize=14, fontweight='bold')
    ax.set_xlabel('Queue Index (X)')
    ax.set_ylabel('Queue Index (Y)')
    
    # Add grid for better visualization
    ax.set_xticks(np.arange(0, 32, 4))
    ax.set_yticks(np.arange(0, 32, 4))
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    return fig


def main():
    parser = argparse.ArgumentParser(description='Generate images for Corundum project')
    parser.add_argument('-t', '--type', choices=['topology', 'performance', 'queues', 'all'], 
                       default='topology', help='Type of image to generate')
    parser.add_argument('-o', '--output', type=str, default='generated_image', 
                       help='Output filename (without extension)')
    parser.add_argument('-d', '--directory', type=str, default='.', 
                       help='Output directory')
    parser.add_argument('--dpi', type=int, default=300, help='Output DPI')
    
    args = parser.parse_args()
    
    # Ensure output directory exists
    os.makedirs(args.directory, exist_ok=True)
    
    if args.type == 'topology' or args.type == 'all':
        print("Generating network topology diagram...")
        fig = generate_network_topology()
        output_path = os.path.join(args.directory, f'{args.output}_topology.png')
        fig.savefig(output_path, dpi=args.dpi, bbox_inches='tight')
        print(f"Saved topology diagram to: {output_path}")
        plt.close(fig)
    
    if args.type == 'performance' or args.type == 'all':
        print("Generating performance chart...")
        fig = generate_performance_chart()
        output_path = os.path.join(args.directory, f'{args.output}_performance.png')
        fig.savefig(output_path, dpi=args.dpi, bbox_inches='tight')
        print(f"Saved performance chart to: {output_path}")
        plt.close(fig)
    
    if args.type == 'queues' or args.type == 'all':
        print("Generating queue utilization heatmap...")
        fig = generate_queue_utilization()
        output_path = os.path.join(args.directory, f'{args.output}_queues.png')
        fig.savefig(output_path, dpi=args.dpi, bbox_inches='tight')
        print(f"Saved queue utilization heatmap to: {output_path}")
        plt.close(fig)
    
    print("Image generation complete!")


if __name__ == '__main__':
    main()