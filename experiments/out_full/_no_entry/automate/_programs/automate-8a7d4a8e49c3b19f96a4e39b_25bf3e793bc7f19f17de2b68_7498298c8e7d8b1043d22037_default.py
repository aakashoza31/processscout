import sand3d as s3d
import math


def linkage():
    pin_support = pin_support_body()
    link_carriage = carriage(pin_support, "link_carriage", x=676.25, y=1382.01, z=422.82, rx=166.47, ry=-9.03, rz=0)
    return s3d.assembly("linkage", pin_support, link_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    link_carriage = s3d.at(link_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", link_carriage, frame, kind="prismatic", range=(-544.6, 0))
    s3d.joint(f"{name}_spin", link_carriage, frame, kind="continuous")
    return link_carriage


def pin_support_body():
    pivot_pin_piece = pivot_pin("pivot_pin")
    s3d.transform(pivot_pin_piece, x=598.79, y=1500.84, z=910.62, rx=76.47, ry=-9.03, rz=0)
    return s3d.group("pin_support", pivot_pin_piece)


def link_carriage_body(name):
    piece = connecting_link(f"{name}_piece")
    s3d.transform(piece, x=-606.76, y=1458.47, z=-153.85, rx=90, ry=0, rz=112.59)
    return s3d.group(name, piece)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(459.74), 1016.0, both=True), rx=90)


def connecting_link(name, length=4533.94, depth=635, height=1268):
    a = -1579.65
    b = 1785.85
    da = 1270
    db = 889
    web_profile = s3d.poly([(a, -da / 2), (b, -db / 2), (b, db / 2), (a, da / 2)])
    web = s3d.extrude(name, web_profile, depth, both=True)
    web = s3d.at(web, rx=90)
    left = s3d.at(s3d.cylinder("left_end", da, depth), x=a, y=depth / 2, rx=90)
    right = s3d.at(s3d.cylinder("right_end", db, depth), x=b, y=depth / 2, rx=90)
    link = s3d.join(web, left, right)
    s3d.hole(link, 462.32, on=s3d.Frame((a, 0, 0), normal=(0, 1, 0)))
    s3d.hole(link, 497.69, on=s3d.Frame((b, 0, 0), normal=(0, 1, 0)))
    return link
