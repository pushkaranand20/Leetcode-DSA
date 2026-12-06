class Solution {
public:
    int subtractProductAndSum(int n) {
    long long sum =0;
    long long product =1;
    while(n>0){
       int temp=n%10;
        n=n/10;
        sum = sum + temp;
        product = product*temp;
    }
    int result = product-sum;
    return result;
}
};
