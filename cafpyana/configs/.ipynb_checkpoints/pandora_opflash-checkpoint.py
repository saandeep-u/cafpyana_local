from makedf.makedf import *

# DFS = [make_pandora_df, make_hdrdf, make_potdf_bnb, make_mcnudf, make_opflashdf]

# I am editing the DFS part to include showers as well, 
DFS = [make_all_pandora_df, make_hdrdf, make_potdf_bnb, make_mcnudf, make_opflashdf]
NAMES = ["evt", "hdr", "pot", "mcnu", "opflash"]
