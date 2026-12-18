# AutoSort AI: Automatic Trash Sorter

An independent project by students of Emerald High School, presented at **DEDA 2025** (Dublin Engineering and Design Academy).

**Team:** Riddhish Saravanan, Yashmit Sunkara, Prasham Yadathore, Eshaan Savanur

AutoSort AI is a low-cost, modular attachment that sits on top of an ordinary open-top trash can. You drop trash in, a camera identifies it with a YOLOv5 model, and servos steer it into the correct bin section. Nothing to press, nothing to scan.

![The AutoSort AI prototype on a trash can](images/build.png)

## Why

Less than 35% of the world's waste ends up recycled properly, and missorting is a big part of that. Missorted waste means more landfill, higher costs and more methane. Commercial smart bins exist (Bin-E at $10k+, TrashBot at $5k+), but they are expensive, bulky and slow to scan. We wanted something cheap, scalable and easy to use.

## What we built

- **Brain:** a Raspberry Pi running a custom-trained **YOLOv5** model that classifies each item (plastic, paper, metal, organic).
- **Mechanics:** a VEX beam frame, a conveyor belt driven by a single VEX V5 motor with gears and belts, servo-powered gates, and a servo-spun indexer that drops each item into the right section.
- **Cost:** under $200 in total.
- **Power:** runs from a portable 5V USB supply.
- **Modular:** designed as small clips so the same attachment can fit different trash cans.

![Live detection](images/detection-example.png)

## How it works

1. An item rides the conveyor into the camera's view.
2. `newdetect.py` / `yolov5-servo-integration.py` run YOLOv5 inference on the camera feed with the trained weights (`trashnewer.pt`).
3. The detected class decides which servo routine runs (`spin_plastic`, `spin_metal`, `organic`, and so on), using `gpiozero` on the Pi's GPIO pins.
4. A per-class cooldown stops one item triggering the servos twice. If nothing is detected for a set time, the indexer rotates on its own so the bin doesn't jam. Classes like "clothes" and "printing industry" are ignored.

## Training

I trained the model on thousands of images from open-source trash datasets, with `yolov5s.pt` as the starting point.

- `newtrainscript.py` turns a class-per-folder image dataset into YOLO format: a 70/15/15 train/val/test split, with each image labeled by its folder's class using a full-frame box.
- `tempscript.py` splits a labeled image and label folder into train/val/test.
- Results of our final model:

| F1 vs. confidence | Recall vs. confidence |
|---|---|
| ![F1 curve](images/f1-confidence-curve.png) | ![Recall curve](images/recall-confidence-curve.png) |

The F1 curve peaks at about 0.55 and recall tops out at about 0.77. In real use, accuracy hovered around **60%**, limited by our training resources.

## Repo contents

| File | What it is |
|---|---|
| `yolov5-servo-integration.py` | Full detection loop with servo control and timeout rotation |
| `modified-yolov5-servo-code-v3.py`, `v4.py` | Earlier and later versions of the servo logic |
| `newdetect.py`, `main.py` | Detection helper that returns the current label and confidence, plus a small entry point |
| `newtrainscript.py`, `tempscript.py` | Dataset preparation scripts |
| `trashnewer.pt` | Our trained YOLOv5 weights |
| `images/` | Photos and training graphs |

## Running it

```bash
git clone https://github.com/ultralytics/yolov5
cd yolov5 && pip install -r requirements.txt
pip install gpiozero          # Raspberry Pi only
# copy yolov5-servo-integration.py and trashnewer.pt into the yolov5 folder, then:
python yolov5-servo-integration.py --weights trashnewer.pt --source 0
```

Edit the dataset paths at the top of `newtrainscript.py` and `tempscript.py` first; they point at folders on my own machine.

## Next steps

- Make it more modular with a ready-made set of clips that fit any trash can.
- Train on more data with better hardware to improve the ~60% accuracy.
- Shrink the design with a wider choice of parts.

## Credits and license

Built on [Ultralytics YOLOv5](https://github.com/ultralytics/yolov5). The detection scripts are modified versions of its `detect.py` and keep its **AGPL-3.0** license. Dataset images came from open-source trash datasets. We earned a $500 grant and mentorship from investor Noel Moldvai at DEDA 2025.
