import layoutparser as lp
from PIL import Image
IMAGE_PATH = "pocs/layout_parser/page_1.png"
image = Image.open(IMAGE_PATH)
model = lp.models.Detectron2LayoutModel("lp://PubLayNet/faster_rcnn_R_50_FPN_3x/config")
layout = model.detect(image)

for block in layout:
    if block.type == "Image":
        crop = image.crop(block.coordinates)
        crop.save(f"{block.type}_{block.id}.png")