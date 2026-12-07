# Drawing a CMUImage must not change the model. The MVC violation checker
# hashes the model before and after redrawAll, so a CMUImage in the model that
# reads or converts its pixels on the first draw looks like a model change.
# Image.open reads pixels lazily, so this covers PIL's own state as well.
from PIL import Image as PILImage

def onAppStart(app):
    app.cmuImage = CMUImage(PILImage.open('sample.jpg'))

def redrawAll(app):
    drawImage(app.cmuImage, app.width/2, app.height/2, width=100, height=100,
              align='center')
