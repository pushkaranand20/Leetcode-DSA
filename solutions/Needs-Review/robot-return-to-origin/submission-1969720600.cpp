class Solution {
public:
    bool judgeCircle(string moves) {
        if(moves.size()==1) return false;
        int xindex=0, yindex=0;
        for(int i=0;i<moves.size();i++){
            switch(moves[i]){
                case 'U':
                    yindex+=1;
                    break;
                case 'D':
                    yindex-=1;
                    break;
                case 'R':
                    xindex+=1;
                    break;
                case 'L':
                    xindex-=1;
                    break;
            }
        }

        if(xindex==0 && yindex==0) return true;
        return false;
        
    }
};
