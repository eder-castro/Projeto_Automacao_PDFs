import os
from config import PASTA_PDFS
from text_pdf import extrair_dados_PDFSelecionavel
from image_pdf import executa_PDFImg

if __name__ == "__main__":
    processados_selec = 0   
    processados_img = 0
    problema_selec = []
    arquivos_para_reprocessar = 0
    arquivos_nao_processados = []
    dados_extraidos = []

    # 1. Listar o conteúdo da pasta principal
    itens_na_pasta_principal = os.listdir(PASTA_PDFS)
    
    for item in itens_na_pasta_principal:
        caminho_completo_item = os.path.join(PASTA_PDFS, item)
        
        # 2. Verificar se o item é uma subpasta (de primeiro nível)
        if os.path.isdir(caminho_completo_item):
            nome_subpasta = item
            arquivos_nao_processados = []
            subpastas_contadas = 0
            arquivos_contados = 0
            
            # 3. Listar o conteúdo DESSA subpasta
            itens_na_subpasta = os.listdir(caminho_completo_item)
            for arquivo in itens_na_subpasta:
                caminho_completo_sub_item = os.path.join(caminho_completo_item, arquivo)
                
                if os.path.isdir(caminho_completo_sub_item):
                    subpastas_contadas += 1
                else:
                    if arquivo.lower().endswith('.pdf'):
                        arquivos_contados += 1
                        print("- - - - - Processando arquivo ", arquivo, " com a função SELEC - - - - -")
                        
                        try:
                            # Chama a função do módulo text_pdf
                            dados, status = extrair_dados_PDFSelecionavel(caminho_completo_sub_item, arquivo)
                            
                            if status == "reprocessar":
                                arquivos_nao_processados.append(arquivo)
                                arquivos_para_reprocessar += 1
                            else:
                                dados_extraidos.append(dados)
                                processados_selec += 1
                                if status == "problema_parcial":
                                    problema_selec.append(arquivo)
                        except Exception as e:
                            print(f"Erro ao ler o PDF {arquivo}: {e}")
                    else:
                        print(f"Ignorando arquivo não-PDF (provavelmente do sistema): {arquivo}")
            
            print(f"\n--- Total de arquivos processados pelo Selec = {processados_selec} ---")
            
            # Reprocessamento OCR (IMG) para os que falharam nesta subpasta específica
            if arquivos_nao_processados:
                print(f"\n--- Reprocessando {arquivos_para_reprocessar} arquivos em {nome_subpasta} que não foram processados inicialmente ---")
                for arquivo_reprocessar in arquivos_nao_processados:
                    print("- - - - - Reprocessando arquivo ", arquivo_reprocessar, "com a função IMG - - - - -")
                    processados_img += 1
                    
                    caminho_reprocessar = os.path.join(caminho_completo_item, arquivo_reprocessar)
                    
                    # Chama a função do módulo image_pdf
                    resultados_ocr = executa_PDFImg(caminho_reprocessar, arquivo_reprocessar)
                    if resultados_ocr:
                        for res in resultados_ocr:
                            dados_extraidos.append(res)
                            
            arquivos_para_reprocessar = 0
            arquivos_nao_processados.clear()

    # Prints finais idênticos ao seu código original
    print("\n- - - - - - - - - - - - - - - - - - DADOS  EXTRAÍDOS - - - - - - - - - - - - - - - - - -")
    for item in dados_extraidos:
        print(item)
    print("- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -\n")
    print(f"Total de arquivos processados pelo Selec = {processados_selec}")
    print(f"Total de arquivos processados pelo Img = {processados_img}")
    print(f"TOTAL DE {processados_selec + processados_img} ARQUIVOS PROCESSADOS...")
    print(problema_selec)