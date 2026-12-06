class Solution {
public:
    int robotSim(vector<int>& commands, vector<vector<int>>& obstacles) {
        
        //obstacles map creation to reduce search complexity
        map<pair<int,int>,int> mp;
        for(int i=0;i<obstacles.size();i++){
            mp.insert({{obstacles[i][0],obstacles[i][1]},1});
        }

    
        char dir = 'N';
        int x=0, y=0, maxm = 0;
        for(int i=0;i<commands.size();i++){
            if(commands[i]==-1){
                switch(dir){
                    case 'N':
                        dir = 'E';
                        break;
                    case 'E':
                        dir = 'S';
                        break;
                    case 'S':
                        dir = 'W';
                        break;
                    case 'W':
                        dir = 'N';
                        break;
                }
            }else if(commands[i]==-2){
                switch(dir){
                    case 'N':
                        dir = 'W';
                        break;
                    case 'W':
                        dir = 'S';
                        break;
                    case 'S':
                        dir = 'E';
                        break;
                    case 'E':
                        dir = 'N';
                        break;
                }
            }else{
                int curr=commands[i];
                if (dir == 'N') {
                    for (int j = 0; j < curr; j++) {
                        if (mp.find({x,(y + 1)})!=mp.end()) break;
                        y++;
                    }
                } else if (dir == 'S') {
                    for (int j = 0; j < curr; j++) {
                        if (mp.find({x,(y - 1)})!=mp.end()) break;
                        y--;
                    }
                } else if (dir == 'W') {
                    for (int j = 0; j < curr; j++) {
                        if (mp.find({(x - 1),y})!=mp.end()) break;
                        x--;
                    }
                } else if (dir == 'E') {
                    for (int j = 0; j < curr; j++) {
                        if (mp.find({(x + 1), y})!=mp.end()) break;
                        x++;
                    }
                }

                maxm = max(maxm, x * x + y * y);
            }
        }
        return maxm;
    }
};
