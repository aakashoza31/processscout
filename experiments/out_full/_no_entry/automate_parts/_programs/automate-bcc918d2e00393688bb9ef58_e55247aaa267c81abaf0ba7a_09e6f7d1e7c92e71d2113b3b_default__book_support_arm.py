import math

import sand3d as s3d


def book_support_arm_alone():
    b0 = book_support_arm_body()
    return s3d.assembly("book_support_arm_alone", b0)


def book_support_arm_body():
    return s3d.group(
        "book_support_arm_body",
        s3d.transform(book_support_arm("book_support_arm"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def book_support_arm(name, width=12.7, length=152.4, height=19.05, bore_d=6.4):
    arm = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    shoulder = s3d.at(s3d.box("shoulder", width, 19.05, height / 2), y=-53.975)
    s3d.cut(arm, shoulder)
    s3d.hole(arm, bore_d, on=s3d.Frame((0, 63.5, 0), normal=(1, 0, 0)))
    return arm
