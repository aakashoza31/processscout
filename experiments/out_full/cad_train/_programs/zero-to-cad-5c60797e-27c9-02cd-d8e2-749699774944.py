import sand3d as s3d

L = 80.0
H = 40.0
T = 5.0
RW = 8.0
RH = 4.0
RIB_OFFSET = 12.0
HOLE_D = 6.0
HOLE_X = 30.0
CH = 0.5
TAB_LEN = 12.0
TAB_THK = 3.0

base = s3d.extrude("Base", s3d.rect(L, H), T)
s3d.pocket(base, s3d.rect(L - 10.0, H - 20.0), depth=T)
s3d.chamfer(base, CH, edges="all", angle=30.0)
rib = s3d.extrude("Rib", s3d.rect(L, RW), RH)
ribs = [s3d.at(s3d.copy(rib), y=RIB_OFFSET), s3d.at(rib, y=-RIB_OFFSET)]
tab = s3d.extrude("Tab", s3d.rect(TAB_LEN, T), TAB_THK)
tabs = [s3d.at(s3d.copy(tab), x=-L / 2 + TAB_LEN / 2), s3d.at(tab, x=L / 2 - TAB_LEN / 2)]
s3d.join(base, ribs, tabs)