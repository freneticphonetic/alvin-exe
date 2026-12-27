#include "simon.h"
#include <algorithm>
#include <cmath>
float simon_sample(float x,float gain,float crush){
if(!std::isfinite(x)||!std::isfinite(gain)||!std::isfinite(crush))return 0;
float steps=std::exp2(15-12*std::clamp(crush,0.f,1.f));
return std::clamp(std::round(std::clamp(x,-1.f,1.f)*steps)/steps*std::clamp(gain,0.f,.7f),-.7f,.7f);
}
