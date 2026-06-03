
set env() SRAMLIBIN
set env() SRAMLIBNAME
set env() SRAMLIBOUT

read_lib $env(SRAMLIBIN)
write_lib $env(SRAMLIBNAME) -format db -output $env(SRAMLIBOUT)

