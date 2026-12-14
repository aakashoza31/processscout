import sand3d as s3d

W1 = 30
H1 = 20
TW = 8
TH = 6
W2 = 15
H2 = 10
LOFT_HEIGHT = 30

bottom = s3d.at(s3d.poly([(-W1 / 2, -H1 / 2), (W1 / 2, -H1 / 2), (W1 / 2 + TW, -TH / 2), (W1 / 2 + TW, TH / 2), (W1 / 2, H1 / 2), (-W1 / 2, H1 / 2)]))
top = s3d.at(s3d.poly([(-W2 / 2, -H2 / 2), (W2 / 2, -H2 / 2), (W2 / 2 + TW, -TH / 2), (W2 / 2 + TW, TH / 2), (W2 / 2, H2 / 2), (-W2 / 2, H2 / 2)]), z=LOFT_HEIGHT)
s3d.loft("Loft", bottom, top)