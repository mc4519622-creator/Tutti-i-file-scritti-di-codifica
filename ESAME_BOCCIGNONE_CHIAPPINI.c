#include stdio.h

int main(){
	int * A;
	int * B;
	int N;
	int accumulator = 0;
	scanf('%d',N);
	for(int i = 0; i < N;i++){
		scanf('%d',A[i]);
		scanf('%d',B[i]);
	}
	for(int i = 0; i < N;i++){
		for (int j = 0, j < N;j++){
			accumulator += A[i]*B[i-j];
		}
	}
	printf('%d',accumulator);
	return 0;