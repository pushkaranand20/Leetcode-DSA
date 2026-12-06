class Solution {
public:
    double solve(double x, int n){
        if(n==0) return 1.0;
        double temp = solve(x,n/2);
        if(n%2==0) return temp*temp;
        return temp*temp*x;
    }
    double myPow(double x, int n) {
        if(x==0) return x; 
        int temp = 0;
        if(n<0){
            temp = -1;
        }
        double ans  = solve(x,n);
        if(temp<0) return 1/ans;
        else return ans;
    }
};
