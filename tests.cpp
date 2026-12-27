#include "simon.h"
#include <cmath>
#include <limits>
int main(){if(std::abs(simon_sample(1,1,0)-.7f)>.001f)return 1;if(simon_sample(1,0,0)!=0)return 2;if(simon_sample(std::numeric_limits<float>::quiet_NaN(),1,0)!=0)return 3;return 0;}
