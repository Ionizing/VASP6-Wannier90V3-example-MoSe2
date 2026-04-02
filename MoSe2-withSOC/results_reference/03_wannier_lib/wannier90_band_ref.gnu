set style data dots
set nokey
set xrange [0: 2.98517]
set yrange [ -7.73774 :  4.20904]
set arrow from  1.09265,  -7.73774 to  1.09265,   4.20904 nohead
set arrow from  1.72349,  -7.73774 to  1.72349,   4.20904 nohead
set xtics ("G"  0.00000,"M"  1.09265,"K"  1.72349,"G"  2.98517)
 plot "wannier90_band.dat"
