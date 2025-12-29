# from ultralytics import YOLO

# # Lightweight model use korchi
# model = YOLO("yolov8n.pt")  # 'n' = nano, or use 'yolov8s.pt' for better accuracy

# # Training start
# model.train(
#     data="D:/FireSmokeDataset.v2i.yolov8/data.yaml",
#     epochs=50,              # Number of times data will loop
#     imgsz=640,              # Image size
#     batch=16,               # Number of images per training step
#     project="FireSmokeDetection",  # Output folder
#     name="yolov8n_custom45",         # Sub-folder under runs/detect/
#     workers=0               # Especially for Windows to avoid multiprocessing issues
# )









# from ultralytics import YOLO



# # Load the YOLOv8 nano model (fastest, good for quick deployment)
# model = YOLO("yolo11m.pt")  

# # Train with standard config for 50 epochs
# model.train(
#     data="D:/FireSmokeDataset.v2i.yolov11_12000/data.yaml",  # Path to your dataset config
#     epochs=10,              # Full training cycles
#     imgsz=640,              # Standard YOLOv8 training size
#     batch=16,               # Standard for 8GB GPU (your RTX 3050)
#     project="FireSmokeDetection",
#     name="yolov11_custom",
#     device="0",             # Use GPU
#     workers=0,              # For Windows compatibility
#     patience=15,            # Early stop if val doesn’t improve
#     save=True,              # Save best model
#     save_period=10,         # Save checkpoints every 10 epochs
#     verbose=True            # Print training details
# )






# from ultralytics import YOLO

# def run_training():
#     # Load model
#     model = YOLO("yolo11m.pt")  # or "yolo11s.pt"

#     # Train model
#     train_results = model.train(
#         data="D:/FireSmokeDataset.v2i.yolov11_12000/data.yaml",
#         epochs=50,
#         imgsz=640,
#         device=0,  # GPU
#         project="D:/agun/NEWFireSmokeDataset_YoloModels/FireSmokeDetection",
#         name="yolov11_custom5_optimized43",

#         # Data Augmentations
#         translate=0.1,
#         scale=0.5,
#         fliplr=0.5,

#         # Training settings
#         patience=20,
#         verbose=True
#     )

# if __name__ == '__main__':
#     import multiprocessing
#     multiprocessing.freeze_support()  # Optional but good practice on Windows
#     run_training()




# from ultralytics import YOLO

# def run_tuning_and_training():
#     # Load your custom model
#     model = YOLO("yolo11m.pt")  # Must exist in your folder

#     # Step 1: Hyperparameter Tuning (no n_trials!)
#     model.tune(
#         data="D:/FireSmokeDataset.v2i.yolov11_12000/data.yaml",
#         epochs=20,  # Fewer for tuning
#         imgsz=640,
#         device=0,
#         project="D:/agun/NEWFireSmokeDataset_YoloModels/FireSmokeDetection",
#         name="yolov11m_tuned"
#     )

#     # Step 2: Final Training using best hyp
#     model.train(
#         data="D:/FireSmokeDataset.v2i.yolov11_12000/data.yaml",
#         epochs=50,
#         imgsz=640,
#         device=0,
#         project="D:/agun/NEWFireSmokeDataset_YoloModels/FireSmokeDetection",
#         name="yolov11m_final",

#         hyp="runs/tune/yolov11m_tuned/hyp_opt.yaml",  # From tuning step

#         # Augmentations
#         translate=0.1,
#         scale=0.5,
#         fliplr=0.5,

#         # Other options
#         patience=20,
#         verbose=True
#     )

# if __name__ == '__main__':
#     import multiprocessing
#     multiprocessing.freeze_support()
#     run_tuning_and_training()
















from ultralytics import YOLO

def run_training_with_tuned_hyp():
    # Load last checkpoint from tuning step
    model = YOLO("D:/agun/NEWFireSmokeDataset_YoloModels/FireSmokeDetection/yolov11m_tuned2/weights/best.pt")

    # Load best hyperparameters manually from YAML
    import yaml
    with open("D:/agun/NEWFireSmokeDataset_YoloModels/FireSmokeDetection/yolov11m_tuned2/best_hyperparameters.yaml", "r") as f:
        tuned_hyp = yaml.safe_load(f)

    # Add additional custom arguments if needed
    tuned_hyp.update({
        "epochs": 50,
        "imgsz": 640,
        "device": 0,
        "project": "D:/agun/NEWFireSmokeDataset_YoloModels/FireSmokeDetection",
        "name": "yolov11m_final",
        "translate": 0.1,
        "scale": 0.5,
        "fliplr": 0.5,
        "patience": 20,
        "verbose": True,
    })

    # Train with loaded hyperparameters
    model.train(**tuned_hyp)

if __name__ == '__main__':
    import multiprocessing
    multiprocessing.freeze_support()
    run_training_with_tuned_hyp()
