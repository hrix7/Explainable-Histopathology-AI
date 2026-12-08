# Verified synthetic starter benchmark

Synthetic RGB cell-density classification with train-only centroids and block occlusion sensitivity. Not histological cancer detection, Grad-CAM or a causal explanation.

Original synthetic fixtures only; no clinical performance.

```json
{
  "model": {
    "mean": [
      0.6770969498910675,
      0.5564304193899781,
      0.7215459331880901,
      0.27652391975308643
    ],
    "sd": [
      0.0666954349169077,
      0.06010309428563361,
      0.03855154681881969,
      0.12882080352728503
    ],
    "centers": [
      [
        0.9918786256924851,
        0.9895158356657059,
        0.9864985685365101,
        -0.992053025613727
      ],
      [
        -0.9918786256924839,
        -0.989515835665701,
        -0.9864985685365151,
        0.9920530256137268
      ]
    ],
    "fit_split": "train"
  },
  "validation": {
    "confusion_rows_true": [
      [
        3,
        0
      ],
      [
        0,
        3
      ]
    ],
    "accuracy": 1.0,
    "macro_f1_defined_classes": 1.0,
    "per_class_f1": [
      1.0,
      1.0
    ],
    "cohens_kappa": 1.0,
    "support": 6,
    "quadratic_weighted_kappa": 1.0,
    "predictions": [
      0,
      1,
      0,
      1,
      0,
      1
    ]
  },
  "test": {
    "confusion_rows_true": [
      [
        3,
        0
      ],
      [
        0,
        3
      ]
    ],
    "accuracy": 1.0,
    "macro_f1_defined_classes": 1.0,
    "per_class_f1": [
      1.0,
      1.0
    ],
    "cohens_kappa": 1.0,
    "support": 6,
    "quadratic_weighted_kappa": 1.0,
    "predictions": [
      0,
      1,
      0,
      1,
      0,
      1
    ]
  },
  "occlusion_example": [
    {
      "x": 0,
      "y": 0,
      "size": 6,
      "density_score_drop": 0.010416666666666657
    },
    {
      "x": 6,
      "y": 0,
      "size": 6,
      "density_score_drop": 0.01215277777777779
    },
    {
      "x": 12,
      "y": 0,
      "size": 6,
      "density_score_drop": 0.0034722222222222376
    },
    {
      "x": 18,
      "y": 0,
      "size": 6,
      "density_score_drop": 0.0034722222222222376
    },
    {
      "x": 0,
      "y": 6,
      "size": 6,
      "density_score_drop": 0.0069444444444444475
    },
    {
      "x": 6,
      "y": 6,
      "size": 6,
      "density_score_drop": 0.01215277777777779
    },
    {
      "x": 12,
      "y": 6,
      "size": 6,
      "density_score_drop": 0.008680555555555552
    },
    {
      "x": 18,
      "y": 6,
      "size": 6,
      "density_score_drop": 0.008680555555555552
    },
    {
      "x": 0,
      "y": 12,
      "size": 6,
      "density_score_drop": 0.008680555555555552
    },
    {
      "x": 6,
      "y": 12,
      "size": 6,
      "density_score_drop": 0.01215277777777779
    },
    {
      "x": 12,
      "y": 12,
      "size": 6,
      "density_score_drop": 0.008680555555555552
    },
    {
      "x": 18,
      "y": 12,
      "size": 6,
      "density_score_drop": 0.008680555555555552
    },
    {
      "x": 0,
      "y": 18,
      "size": 6,
      "density_score_drop": 0.019097222222222238
    },
    {
      "x": 6,
      "y": 18,
      "size": 6,
      "density_score_drop": 0.0069444444444444475
    },
    {
      "x": 12,
      "y": 18,
      "size": 6,
      "density_score_drop": 0.010416666666666657
    },
    {
      "x": 18,
      "y": 18,
      "size": 6,
      "density_score_drop": 0.0069444444444444475
    }
  ]
}
```

Split audit: {"records": 30, "groups": 15, "split_records": {"train": 18, "validation": 6, "test": 6}, "duplicate_payloads": 0, "group_overlap": 0}
Data SHA256: 939a68307e36a42fdd1263ed48f6f9c73fd32ad570b4a6f444e11b6c7f4d62b9
