import pandas as pd
import matplotlib.pyplot as plt

# Load the data
df = pd.read_csv('data/mrr_data.csv')

# Calculate the average MRR growth
average_mrr_growth = df['MRR_Growth'].mean()

# Industry benchmark
industry_benchmark = 15

# Create the visualization
plt.figure(figsize=(10, 6))
plt.bar(df['Quarter'], df['MRR_Growth'], color='skyblue', label='Quarterly MRR Growth')
plt.axhline(y=industry_benchmark, color='r', linestyle='--', label=f'Industry Benchmark ({industry_benchmark})')
plt.axhline(y=average_mrr_growth, color='g', linestyle='--', label=f'Average MRR Growth ({average_mrr_growth:.2f})')

# Add titles and labels
plt.title('Quarterly MRR Growth vs. Industry Benchmark')
plt.xlabel('Quarter')
plt.ylabel('MRR Growth (%)')
plt.legend()
plt.ylim(0, 20)

# Save the visualization
# The plot is saved as a PNG file in the 'visualizations' directory.
plt.savefig('visualizations/mrr_growth_analysis.png')

print(f"Average MRR Growth: {average_mrr_growth:.2f}")
print("Visualization saved to visualizations/mrr_growth_analysis.png")
