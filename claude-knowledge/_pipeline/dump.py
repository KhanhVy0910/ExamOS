# in gọn câu có phương án chưa có giải thích: dump.py <môn> <doc> [từ] [đến]
import sys,json,os
H=os.path.dirname(os.path.abspath(__file__));s,d=sys.argv[1:3];a,b=int((sys.argv+['0'])[3]) if len(sys.argv)>3 else 0,int(sys.argv[4]) if len(sys.argv)>4 else 9999
X=json.load(open(f'{H}/../{s}/explanations.json',encoding='utf8'));D=json.load(open(f'{H}/../{s}/questions/{d}.json',encoding='utf8'));D=D.get('questions') if isinstance(D,dict) else D
for q in [q for q in D if q.get('options') and q['id'] not in X][a:b]:
    print(f"#{q['id'].split(':')[1]} [{','.join(q.get('answer') or [])or '?'}|{q.get('answer_source')}] "+' '.join(q['stem'].split())+(' [HÌNH]' if q.get('images') else ''));print('  '+' ; '.join(o['key']+')'+' '.join(o['text'].split()) for o in q['options']))
