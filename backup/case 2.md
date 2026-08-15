✨ ▎ 这段 Python 想实现「统计列表每个元素出现次数」，但结果不对。请找 bug、说明原因、给修正代码，并补 3 个测试用例（含边界）。                              

    ▎ def count_occurrences(lst):                                                                                                                            

    ▎     result = {}                                                                                                                                        

    ▎     for item in lst:                                                                                                                                   

    ▎         if result[item]:                                                                                                                               

    ▎             result[item] += 1                                                                                                                          

    ▎         else:                                                                                                                                          

    ▎             result[item] = 1                                                                                                                           

    ▎     return result                                                                                                                                      

 ● The user is asking a simple Python question in Chinese. This is a pure Q&A request — find the bug, explain, give fixed code, and 3 test cases. No need for

   tools really; this is conversational/informational. I could just answer directly.                                                                         

   ... (36 more lines, ctrl+o to expand)

 ● Bug 在哪                                                                                                                                                  

   if result[item]: 这一行。元素第一次出现时，result 里还没有这个键，result[item] 会直接抛 KeyError，程序在第一个元素就崩了，根本走不到计数逻辑。            

   原因                                                                                                                                                      

   • 作者的意图是「判断这个元素是否已经记录过」，但写成了按键取值再判断真假。                                                                                

   • 正确做法是判断键是否存在：if item in result:（或用 dict.get）。                                                                                         

   • 顺带说一句，即使键存在，用值的真假做分支也是隐患——虽然计数场景里值最小为 1 不会出错，但「值为 0/空即不存在」的写法本身就不严谨。                        

   修正代码                                                                                                                                                  

   ```python                                                                                                                                                 

     def count_occurrences(lst):                                                                                                                             

         result = {}                                                                                                                                         

         for item in lst:                                                                                                                                    

             result[item] = result.get(item, 0) + 1                                                                                                          

         return result                                                                                                                                       

   ```                                                                                                                                                       

   等价的最小改动版是把 if result[item]: 改成 if item in result:；实际工程里更推荐 collections.Counter(lst)，一行搞定。                                      

   3 个测试用例（含边界）                                                                                                                                    

   ```python                                                                                                                                                 

     def test_count_occurrences():                                                                                                                           

         # 常规：重复元素正确累加                                                                                                                            

         assert count_occurrences(["a", "b", "a", "c", "b", "a"]) == {"a": 3, "b": 2, "c": 1}                                                                

         # 边界：空列表返回空字典（循环体不执行，也不应抛 KeyError）                                                                                         

         assert count_occurrences([]) == {}                                                                                                                  

         # 边界：全部元素相同 + 混合类型                                                                                                                     

         assert count_occurrences([1, 1, 1]) == {1: 3}                                                                                                       

         assert count_occurrences([1, "1", 1]) == {1: 2, "1": 1}  # int 1 与 str "1" 是不同键                                                                

   ```                                                                                                                                                       

   修复前这 4 个断言全部会因 KeyError 失败；修复后全部通过。