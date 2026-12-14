import sand3d as s3d

BAR_D = 12.7
BAR_L = 76.2
POST_D = 6.35
TOTAL_H = 38.05
BAR_R = BAR_D / 2

bar = s3d.at(s3d.cylinder("bar", BAR_D, BAR_L), rx=90, y=BAR_L / 2, z=BAR_R)
post = s3d.at(s3d.cylinder("post", POST_D, TOTAL_H - BAR_R), z=BAR_R)
s3d.join(bar, post)