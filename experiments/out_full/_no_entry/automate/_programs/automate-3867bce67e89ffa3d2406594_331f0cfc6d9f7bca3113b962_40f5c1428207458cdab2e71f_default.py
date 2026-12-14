import sand3d as s3d
import math


def folding_linkage():
    anchor_link = anchor_link_body()
    middle_link = link(anchor_link, "middle_link", x=11.22, y=-274.4, z=35.5, rx=-90, ry=-36.17, rz=90)
    end_link = link(middle_link, "end_link", x=558.8, z=22.35, rz=-85.22)
    return s3d.assembly("folding_linkage", anchor_link, middle_link, end_link)


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    link_piece = s3d.at(link_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", link_piece, frame, kind="continuous")
    return link_piece


def anchor_link_body():
    link_piece = s3d.transform(link_bar("link_bar_2"), x=22.4, y=5, z=35.5)
    return s3d.group("anchor_link", link_piece)


def link_body(name):
    link_piece = s3d.transform(link_bar(f"{name}_piece"), x=279.4, y=0, z=11.18, ry=90, rz=90)
    return s3d.group(name, link_piece)


def link_bar(name, w=25.4, length=609.6, h=50.8, wall=3.05):
    outer = s3d.at(s3d.extrude("outer", s3d.rect(w, h, r=wall), length, both=True), rx=90)
    inner = s3d.at(s3d.extrude("inner", s3d.rect(w - 2 * wall, h - 2 * wall, r=wall / 2), length + 2, both=True), rx=90)
    return s3d.cut(outer, inner)
