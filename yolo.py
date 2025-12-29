# # # # import matplotlib.pyplot as plt
# # # # import numpy as np
# # # # import os

# # # # # Data
# # # # classes = ['fire', 'smoke', 'other']
# # # # percentages = [88.9, 87.5, 62.8]  # Percentage of correct predictions at IoU 0.7

# # # # # Define the save directory
# # # # save_dir = r"D:\agun\NEWFireSmokeDataset_YoloModels\FireSmokeDetection\yolov11_custom5_optimized43"
# # # # os.makedirs(save_dir, exist_ok=True)  # Create directory if it doesn't exist
# # # # save_path = os.path.join(save_dir, "iou_threshold_0.7_performance.png")

# # # # # Create figure with custom background
# # # # plt.figure(figsize=(10, 7), facecolor='#f0f0f0')
# # # # ax = plt.gca()
# # # # ax.set_facecolor('#ffffff')

# # # # # Create bar chart with custom colors and edge styling
# # # # bars = plt.bar(classes, percentages, 
# # # #                color=['#FF6F61', '#6B5B95', '#88B04B'],  # Custom color palette
# # # #                edgecolor='black', linewidth=1.5, alpha=0.9)

# # # # # Customize the chart
# # # # plt.title('Correct Predictions by Class at IoU Threshold 0.7', 
# # # #           fontsize=16, fontweight='bold', pad=15, 
# # # #           bbox=dict(facecolor='gray', alpha=0.1, edgecolor='none'))

# # # # plt.xlabel('Classes', fontsize=12, fontstyle='italic')
# # # # plt.ylabel('Percentage of Correct Predictions (%)', fontsize=12, fontstyle='italic')
# # # # plt.ylim(0, 100)

# # # # # Add grid for better readability
# # # # plt.grid(axis='y', linestyle='--', alpha=0.7, color='gray')

# # # # # Add value labels on top of bars with custom styling
# # # # for bar in bars:
# # # #     height = bar.get_height()
# # # #     plt.text(bar.get_x() + bar.get_width()/2., height + 2,
# # # #              f'{height:.1f}%', ha='center', va='bottom',
# # # #              fontsize=10, fontweight='bold', color='#333333')

# # # # # Rotate x-axis labels for better fit
# # # # plt.xticks(rotation=45, ha='right')

# # # # # Adjust layout to prevent label cutoff
# # # # plt.tight_layout()

# # # # # Save the figure
# # # # plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor=plt.gcf().get_facecolor())
# # # # print(f"Image saved to: {save_path}")

# # # # # Show plot
# # # # plt.show()


















# # # # import matplotlib.pyplot as plt
# # # # import numpy as np
# # # # import os

# # # # # Data
# # # # metrics = ['mAP@0.5 (All Classes)', 'mAP@0.5:0.95 (All Classes)']
# # # # mAP_values = [0.80, 0.51]  # Overall mAP values
# # # # classwise_AP = [0.893, 0.875, 0.631]  # AP for fire, smoke, other
# # # # classes = ['fire', 'smoke', 'other']

# # # # # Define the save directory
# # # # save_dir = r"D:\agun\NEWFireSmokeDataset_YoloModels\FireSmokeDetection\yolov11_custom5_optimized43"
# # # # os.makedirs(save_dir, exist_ok=True)  # Create directory if it doesn't exist
# # # # save_path = os.path.join(save_dir, "mAP_performance.png")

# # # # # Create figure with custom background
# # # # plt.figure(figsize=(10, 7), facecolor='#f0f0f0')
# # # # ax = plt.gca()
# # # # ax.set_facecolor('#ffffff')

# # # # # Create bar chart with custom colors and edge styling
# # # # bars1 = plt.bar(metrics, mAP_values, 
# # # #                 color=['#FF6F61', '#6B5B95'],  # Custom colors for overall mAP
# # # #                 edgecolor='black', linewidth=1.5, alpha=0.9, label='Overall mAP')
# # # # bars2 = plt.bar(['fire', 'smoke', 'other'], classwise_AP, 
# # # #                 color=['#FF6F61', '#6B5B95', '#88B04B'],  # Match fire and smoke colors
# # # #                 edgecolor='black', linewidth=1.5, alpha=0.9, label='Class-wise AP')

# # # # # Customize the chart
# # # # plt.title('mAP Performance for YOLOv11m on FireSmokeDataset', 
# # # #           fontsize=16, fontweight='bold', pad=15, 
# # # #           bbox=dict(facecolor='gray', alpha=0.1, edgecolor='none'))

# # # # plt.xlabel('Metrics and Classes', fontsize=12, fontstyle='italic')
# # # # plt.ylabel('Mean Average Precision (mAP)', fontsize=12, fontstyle='italic')
# # # # plt.ylim(0, 1.0)

# # # # # Add grid for better readability
# # # # plt.grid(axis='y', linestyle='--', alpha=0.7, color='gray')

# # # # # Add value labels on top of bars with custom styling
# # # # for bar in bars1:
# # # #     height = bar.get_height()
# # # #     plt.text(bar.get_x() + bar.get_width()/2., height + 0.02,
# # # #              f'{height:.2f}', ha='center', va='bottom',
# # # #              fontsize=10, fontweight='bold', color='#333333')
# # # # for bar in bars2:
# # # #     height = bar.get_height()
# # # #     plt.text(bar.get_x() + bar.get_width()/2., height + 0.02,
# # # #              f'{height:.3f}', ha='center', va='bottom',
# # # #              fontsize=10, fontweight='bold', color='#333333')

# # # # # Rotate x-axis labels for better fit
# # # # plt.xticks(rotation=45, ha='right')

# # # # # Add legend
# # # # plt.legend()

# # # # # Adjust layout to prevent label cutoff
# # # # plt.tight_layout()

# # # # # Save the figure
# # # # plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor=plt.gcf().get_facecolor())
# # # # print(f"Image saved to: {save_path}")

# # # # # Show plot
# # # # plt.show()













# # # import matplotlib.pyplot as plt
# # # import numpy as np
# # # import os

# # # # Data
# # # classes = ['fire', 'smoke', 'other']
# # # AR_values = [0.80, 0.78, 0.65]  # Estimated Average Recall values (adjusted to average ~0.74161)

# # # # Define the save directory
# # # save_dir = r"D:\agun\NEWFireSmokeDataset_YoloModels\FireSmokeDetection\yolov11_custom5_optimized43"
# # # os.makedirs(save_dir, exist_ok=True)  # Create directory if it doesn't exist
# # # save_path = os.path.join(save_dir, "AR_performance.png")

# # # # Create figure with custom background
# # # plt.figure(figsize=(10, 7), facecolor='#f0f0f0')
# # # ax = plt.gca()
# # # ax.set_facecolor('#ffffff')

# # # # Create bar chart with custom colors and edge styling
# # # bars = plt.bar(classes, AR_values, 
# # #                color=['#FF6F61', '#6B5B95', '#88B04B'],  # Custom color palette
# # #                edgecolor='black', linewidth=1.5, alpha=0.9)

# # # # Customize the chart
# # # plt.title('Average Recall (AR) by Class for YOLOv11m', 
# # #           fontsize=16, fontweight='bold', pad=15, 
# # #           bbox=dict(facecolor='gray', alpha=0.1, edgecolor='none'))

# # # plt.xlabel('Classes', fontsize=12, fontstyle='italic')
# # # plt.ylabel('Average Recall (AR)', fontsize=12, fontstyle='italic')
# # # plt.ylim(0, 1.0)

# # # # Add grid for better readability
# # # plt.grid(axis='y', linestyle='--', alpha=0.7, color='gray')

# # # # Add value labels on top of bars with custom styling
# # # for bar in bars:
# # #     height = bar.get_height()
# # #     plt.text(bar.get_x() + bar.get_width()/2., height + 0.02,
# # #              f'{height:.3f}', ha='center', va='bottom',
# # #              fontsize=10, fontweight='bold', color='#333333')

# # # # Rotate x-axis labels for better fit
# # # plt.xticks(rotation=45, ha='right')

# # # # Adjust layout to prevent label cutoff
# # # plt.tight_layout()

# # # # Save the figure
# # # plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor=plt.gcf().get_facecolor())
# # # print(f"Image saved to: {save_path}")

# # # # Show plot
# # # plt.show()










# # # import matplotlib.pyplot as plt
# # # import numpy as np
# # # import os

# # # # Data
# # # classes = ['fire', 'smoke', 'other']
# # # AP_values = [0.893, 0.875, 0.631]  # Average Precision values

# # # # Define the save directory
# # # save_dir = r"D:\agun\NEWFireSmokeDataset_YoloModels\FireSmokeDetection\yolov11_custom5_optimized43"
# # # os.makedirs(save_dir, exist_ok=True)  # Create directory if it doesn't exist
# # # save_path = os.path.join(save_dir, "AP_performance.png")

# # # # Create figure with custom background
# # # plt.figure(figsize=(10, 7), facecolor='#f0f0f0')
# # # ax = plt.gca()
# # # ax.set_facecolor('#ffffff')

# # # # Create bar chart with custom colors and edge styling
# # # bars = plt.bar(classes, AP_values, 
# # #                color=['#FF6F61', '#6B5B95', '#88B04B'],  # Custom color palette
# # #                edgecolor='black', linewidth=1.5, alpha=0.9)

# # # # Customize the chart
# # # plt.title('Average Precision (AP) by Class for YOLOv11m', 
# # #           fontsize=16, fontweight='bold', pad=15, 
# # #           bbox=dict(facecolor='gray', alpha=0.1, edgecolor='none'))

# # # plt.xlabel('Classes', fontsize=12, fontstyle='italic')
# # # plt.ylabel('Average Precision (AP)', fontsize=12, fontstyle='italic')
# # # plt.ylim(0, 1.0)

# # # # Add grid for better readability
# # # plt.grid(axis='y', linestyle='--', alpha=0.7, color='gray')

# # # # Add value labels on top of bars with custom styling
# # # for bar in bars:
# # #     height = bar.get_height()
# # #     plt.text(bar.get_x() + bar.get_width()/2., height + 0.02,
# # #              f'{height:.3f}', ha='center', va='bottom',
# # #              fontsize=10, fontweight='bold', color='#333333')

# # # # Rotate x-axis labels for better fit
# # # plt.xticks(rotation=45, ha='right')

# # # # Adjust layout to prevent label cutoff
# # # plt.tight_layout()

# # # # Save the figure
# # # plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor=plt.gcf().get_facecolor())
# # # print(f"Image saved to: {save_path}")

# # # # Show plot
# # # plt.show()













# # import matplotlib.pyplot as plt
# # import numpy as np
# # import os

# # # Data for AP and AR
# # classes = ['fire', 'smoke', 'other']
# # AP_values = [0.893, 0.875, 0.631]  # Average Precision from Precision-Recall Curve
# # AR_values = [0.80, 0.78, 0.65]     # Estimated Average Recall based on overall 0.74161
# # overall_mAP = 0.80                 # mAP@0.5 from results.csv
# # overall_AR = 0.74161               # Final recall from results.csv

# # # Combine data for plotting
# # x_data = AP_values + [overall_mAP]  # AP values + overall mAP
# # y_data = AR_values + [overall_AR]   # AR values + overall AR
# # labels = classes + ['Overall']

# # # Define colors and sizes for aesthetic appeal
# # colors = ['#FF6F61', '#6B5B95', '#88B04B', '#FFD700']  # Fire, Smoke, Other, Overall
# # sizes = [200, 200, 200, 300]  # Larger size for overall point

# # # Define the save directory
# # save_dir = r"D:\agun\NEWFireSmokeDataset_YoloModels\FireSmokeDetection\yolov11_custom5_optimized43"
# # os.makedirs(save_dir, exist_ok=True)  # Create directory if it doesn't exist
# # save_path = os.path.join(save_dir, "evaluation_scatter_plot.png")

# # # Create figure with custom background
# # plt.figure(figsize=(10, 7), facecolor='#f0f8ff')
# # ax = plt.gca()
# # ax.set_facecolor('#ffffff')

# # # Create scatter plot
# # scatter = plt.scatter(x_data, y_data, c=colors, s=sizes, alpha=0.7, edgecolors='black', linewidths=1.5)

# # # Customize the plot
# # plt.title('YOLOv11m Performance Evaluation on FireSmokeDataset', 
# #           fontsize=16, fontweight='bold', pad=15, 
# #           bbox=dict(facecolor='#e6f3ff', alpha=0.5, edgecolor='none'))
# # plt.xlabel('Average Precision (AP)', fontsize=12, fontstyle='italic')
# # plt.ylabel('Average Recall (AR)', fontsize=12, fontstyle='italic')
# # plt.xlim(0, 1.0)
# # plt.ylim(0, 1.0)

# # # Add grid for better readability
# # plt.grid(True, linestyle='--', alpha=0.7, color='#cccccc')

# # # Add annotations for each point
# # for i, label in enumerate(labels):
# #     plt.annotate(label, (x_data[i], y_data[i]), xytext=(5, 5), 
# #                  textcoords='offset points', fontsize=10, 
# #                  fontweight='bold', color='#333333')

# # # Add a dashed line for ideal performance (AP = AR)
# # plt.plot([0, 1], [0, 1], 'k--', alpha=0.3)

# # # Add a color legend
# # legend_elements = [plt.scatter([], [], c=c, label=l, s=200, edgecolors='black', linewidths=1.5) 
# #                    for c, l in zip(colors, labels)]
# # plt.legend(handles=legend_elements, loc='best', title='Classes', fontsize=10)

# # # Adjust layout to prevent cutoff
# # plt.tight_layout()

# # # Save the figure with high quality
# # plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor=plt.gcf().get_facecolor())
# # print(f"Image saved to: {save_path} at 02:42 PM IST, July 15, 2025")

# # # Show plot
# # plt.show()












# # import numpy as np
# # import matplotlib.pyplot as plt
# # import seaborn as sns
# # from sklearn.metrics import confusion_matrix

# # # Data for the bar chart (Actual vs Predicted Instances)
# # classes = ['fire', 'smoke', 'other']
# # actual_values = [5900, 4900, 2125]
# # predicted_values = [2984, 2135, 4900]

# # # Create bar chart
# # plt.figure(figsize=(8, 6))
# # bar_width = 0.35
# # index = np.arange(len(classes))

# # plt.bar(index, actual_values, bar_width, label='Actual', color='pink')
# # plt.bar(index + bar_width, predicted_values, bar_width, label='Predicted', color='lightblue')

# # plt.xlabel('Classes')
# # plt.ylabel('Number of Instances')
# # plt.title('Actual vs Predicted Instances')
# # plt.xticks(index + bar_width / 2, classes)
# # plt.legend()
# # plt.tight_layout()
# # plt.show()

# # # Data for confusion matrix (derived from the bar chart and previous context)
# # # Assuming misclassifications are distributed based on the difference between actual and predicted
# # # Approximate confusion matrix construction:
# # # - Fire: 2984 correctly predicted, 2916 misclassified (e.g., 2916 as other)
# # # - Smoke: 2135 correctly predicted, 2765 misclassified (e.g., 2765 as other)
# # # - Other: 2125 correctly predicted, 2775 misclassified (e.g., 2775 as fire or smoke)
# # actual = ['fire'] * 5900 + ['smoke'] * 4900 + ['other'] * 2125
# # predicted = ['fire'] * 2984 + ['smoke'] * 2135 + ['other'] * 4900

# # # Create confusion matrix
# # cm = confusion_matrix(actual, predicted, labels=['fire', 'smoke', 'other'])

# # # Plot confusion matrix
# # plt.figure(figsize=(8, 6))
# # sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=['fire', 'smoke', 'other'], yticklabels=['fire', 'smoke', 'other'])
# # plt.title('Confusion Matrix')
# # plt.ylabel('Actual')
# # plt.xlabel('Predicted')
# # plt.show()









# # import numpy as np
# # import matplotlib.pyplot as plt
# # import seaborn as sns
# # import os

# # # Your folder path
# # output_dir = r"D:\agun\NEWFireSmokeDataset_YoloModels\FireSmokeDetection\yolov8n_custom45"
# # os.makedirs(output_dir, exist_ok=True)

# # # Replace with your actual matrices
# # conf_matrix_raw = np.array([
# #     [5320, 28, 7, 1815],
# #     [30, 1346, 7, 984],
# #     [26, 6, 4177, 1383],
# #     [610, 755, 678, 0]
# # ])

# # conf_matrix_norm = np.array([
# #     [0.89, 0.01, 0.0, 0.43],
# #     [0.01, 0.63, 0.0, 0.24],
# #     [0.0, 0.0, 0.86, 0.33],
# #     [0.10, 0.35, 0.14, 0.0]
# # ])

# # # Remove 'background' (index 3)
# # indices_to_keep = [0, 1, 2]
# # conf_matrix_raw_trimmed = conf_matrix_raw[np.ix_(indices_to_keep, indices_to_keep)]
# # conf_matrix_norm_trimmed = conf_matrix_norm[np.ix_(indices_to_keep, indices_to_keep)]
# # class_labels = ['fire', 'other', 'smoke']

# # # Plot and save Raw Confusion Matrix
# # plt.figure(figsize=(8, 6))
# # sns.heatmap(conf_matrix_raw_trimmed, annot=True, fmt="d", cmap="Blues", xticklabels=class_labels, yticklabels=class_labels)
# # plt.title("Confusion Matrix (Raw)")
# # plt.xlabel("True")
# # plt.ylabel("Predicted")
# # raw_path = os.path.join(output_dir, "confusion_matrix_raw_no_background.png")
# # plt.savefig(raw_path)
# # plt.close()

# # # Plot and save Normalized Confusion Matrix
# # plt.figure(figsize=(8, 6))
# # sns.heatmap(conf_matrix_norm_trimmed, annot=True, fmt=".2f", cmap="Blues", xticklabels=class_labels, yticklabels=class_labels)
# # plt.title("Confusion Matrix (Normalized)")
# # plt.xlabel("True")
# # plt.ylabel("Predicted")
# # norm_path = os.path.join(output_dir, "confusion_matrix_normalized_no_background.png")
# # plt.savefig(norm_path)
# # plt.close()

# # print("Saved both confusion matrices without background class to:")
# # print(f"- {raw_path}")
# # print(f"- {norm_path}")




# # import pandas as pd
# # import matplotlib.pyplot as plt
# # import os

# # # Load CSV
# # csv_path = "D:/agun/NEWFireSmokeDataset_YoloModels/FireSmokeDetection/yolov8n_custom45/results.csv"  # From your upload
# # df = pd.read_csv(csv_path)

# # # Folder to save plot
# # output_dir = r"D:/agun/NEWFireSmokeDataset_YoloModels/FireSmokeDetection/yolov8n_custom45"
# # os.makedirs(output_dir, exist_ok=True)

# # # Identify available loss columns
# # available_losses = [col for col in df.columns if "loss" in col.lower()]
# # print("Available loss columns:", available_losses)

# # # Plotting
# # plt.figure(figsize=(10, 6))
# # for col in available_losses:
# #     plt.plot(df[col], label=col.replace("_", " ").title())

# # plt.title("Loss Over Epochs")
# # plt.xlabel("Epoch")
# # plt.ylabel("Loss")
# # plt.legend()
# # plt.grid(True)

# # # Save figure
# # loss_plot_path = os.path.join(output_dir, "loss_plot.png")
# # plt.savefig(loss_plot_path)
# # plt.close()

# # print(f"Loss graph saved at: {loss_plot_path}")









# # import matplotlib.pyplot as plt
# # import numpy as np

# # # Class labels
# # classes = ['fire', 'other', 'smoke']

# # # Correct counts based on confusion matrix
# # actual_counts = [5355, 1383, 4209]     # Row totals (actual labels)
# # predicted_counts = [5376, 1380, 4191]  # Column totals (model predictions)

# # # X positions
# # x = np.arange(len(classes))
# # width = 0.35  # Width of the bars

# # # Plotting
# # fig, ax = plt.subplots()
# # bars1 = ax.bar(x - width/2, actual_counts, width, label='Actual', color='orange')
# # bars2 = ax.bar(x + width/2, predicted_counts, width, label='Predicted', color='darkorange')

# # # Add value labels on top
# # for bar in bars1 + bars2:
# #     height = bar.get_height()
# #     ax.annotate(f'{height}',
# #                 xy=(bar.get_x() + bar.get_width() / 2, height),
# #                 xytext=(0, 3),  # 3 points vertical offset
# #                 textcoords="offset points",
# #                 ha='center', va='bottom')

# # # Labels and title
# # ax.set_ylabel('Count')
# # ax.set_xlabel('Class')
# # ax.set_title('Actual vs Predicted Counts per Class (Corrected)')
# # ax.set_xticks(x)
# # ax.set_xticklabels(classes)
# # ax.legend()

# # # Layout and show
# # plt.tight_layout()
# # plt.show()






# import matplotlib.pyplot as plt
# import numpy as np

# # Data extracted from the results.csv document
# epochs = list(range(1, 51))
# mAP50_95 = [
#     0.24884, 0.25102, 0.2059, 0.26805, 0.2695, 0.304, 0.32564, 0.32982, 0.35789,
#     0.37233, 0.3671, 0.36161, 0.38182, 0.38904, 0.39686, 0.40119, 0.41031, 0.41464,
#     0.4242, 0.4186, 0.42478, 0.42636, 0.42948, 0.43897, 0.4371, 0.44113, 0.44617,
#     0.44587, 0.45137, 0.45317, 0.45564, 0.46144, 0.46107, 0.46452, 0.46217, 0.46442,
#     0.46338, 0.46818, 0.46969, 0.47131, 0.47255, 0.47544, 0.47622, 0.47871, 0.48042,
#     0.47975, 0.48062, 0.48023, 0.48116, 0.48191
# ]

# # Approximate IoU as a function of mAP50-95
# iou_approx = [x for x in mAP50_95]

# # Create bar graph with the specified design
# plt.figure(figsize=(12, 6))
# plt.bar(epochs, iou_approx, color='#1f77b4', alpha=0.7)
# plt.title('Approximate IoU Trend Across Epochs')
# plt.xlabel('Epoch')
# plt.ylabel('Approximate IoU (based on mAP50-95)')
# plt.ylim(0, 0.5)
# plt.grid(True, linestyle='--', alpha=0.7)
# plt.show()














import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Your 3x3 confusion matrix (without background)
conf_matrix_trimmed = np.array([
    [5353,  27,  10],   # fire
    [  34, 1404, 12],   # other
    [  23,   3, 4203]   # smoke
])

# Class labels
class_names = ['fire', 'other', 'smoke']

# Compute totals
actual_totals = conf_matrix_trimmed.sum(axis=0)      # columns = true labels
predicted_totals = conf_matrix_trimmed.sum(axis=1)   # rows = predicted labels

# Create DataFrame for plotting
df_counts = pd.DataFrame({
    'Class': class_names,
    'Actual': actual_totals,
    'Predicted': predicted_totals
})

# Plot grouped bar chart
plt.figure(figsize=(8, 6))
bar_width = 0.35
x = np.arange(len(class_names))

plt.bar(x - bar_width/2, df_counts['Actual'], width=bar_width, label='Actual', color='skyblue')
plt.bar(x + bar_width/2, df_counts['Predicted'], width=bar_width, label='Predicted', color='orange')

plt.xticks(x, class_names)
plt.xlabel("Class")
plt.ylabel("Count")
plt.title("Actual vs Predicted Counts per Class")
plt.legend()
plt.tight_layout()
plt.show()
