#include <stdio.h>
#define MAX 5
int st[MAX], top = -1;              /* -1 means empty */
void push(int x)
{
    if (top == MAX - 1) printf("Overflow\n");
    else st[++top] = x;
}
int pop(void)
{
    if (top == -1) { printf("Underflow\n"); return -1; }
    return st[top--];
}
void display(void)
{
    int i;
    for (i = top; i >= 0; i--) printf("%d ", st[i]);
    printf("\n");
}
int main(void)
{
    push(10); push(20); push(30);
    display();
    printf("popped %d\n", pop());
    display();
    return 0;
}
