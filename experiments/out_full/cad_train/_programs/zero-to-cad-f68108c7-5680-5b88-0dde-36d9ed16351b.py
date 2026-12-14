import sand3d as s3d

OUTER_DIA = 70.0
INNER_CAV_DIA = 20.0
BASE_H = 15.0
SHOULDER_H = 30.0
TOTAL_H = 60.0

profile = [(OUTER_DIA / 2, 0), (OUTER_DIA / 2, BASE_H), (OUTER_DIA / 2, SHOULDER_H), (OUTER_DIA / 2, TOTAL_H), (INNER_CAV_DIA / 2, TOTAL_H), (INNER_CAV_DIA / 2, SHOULDER_H), (INNER_CAV_DIA / 2, BASE_H), (INNER_CAV_DIA / 2, 0)]
s3d.revolve("RevolvedProfile", profile)