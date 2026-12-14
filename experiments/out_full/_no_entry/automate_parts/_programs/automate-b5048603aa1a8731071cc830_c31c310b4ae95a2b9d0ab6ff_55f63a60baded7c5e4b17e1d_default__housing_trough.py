import math

import sand3d as s3d


def housing_trough_alone():
    b0 = housing_trough_body()
    return s3d.assembly("housing_trough_alone", b0)


def housing_trough_body():
    return s3d.group(
        "housing_trough_body",
        s3d.transform(housing_trough("housing_trough"), x=0, y=0, z=130.18, rx=0, ry=0, rz=0),
    )


def housing_trough(
    name,
    length=1046.1,
    width=330.2,
    height=260.35,
    thickness=6.35,
    end_inset=107.95,
    knee_inset=31.75,
    rise=177.8,
    crown=215.9,
    ramp=88.9,
):
    half_l = length / 2
    half_w = width / 2
    half_h = height / 2
    outline = s3d.poly(
        [
            (-half_l, half_w),
            (half_l, half_w),
            (half_l - knee_inset, -thickness),
            (half_l - end_inset, -half_w),
            (-half_l + end_inset, -half_w),
            (-half_l + knee_inset, -thickness),
        ]
    )
    envelope = s3d.extrude(name, outline, height, both=True)
    section = s3d.poly(
        [
            (-half_w, half_h),
            (half_w, half_h),
            (half_w - 76.2, -half_h + thickness),
            (-half_w + 12.7, -half_h),
        ]
    )
    wedge = s3d.at(s3d.extrude("side_draft", section, length, both=True), rx=90, rz=90)
    envelope = s3d.intersect(envelope, wedge)
    under = s3d.poly(
        [
            (-crown / 2 - ramp, -half_h),
            (-crown / 2, -half_h + rise),
            (crown / 2, -half_h + rise),
            (crown / 2 + ramp, -half_h),
        ]
    )
    tool = s3d.at(s3d.extrude("raised_floor", under, width * 2, both=True), rx=90)
    envelope = s3d.cut(envelope, tool)
    return s3d.shell(envelope, thickness, open="top")
